"""
Part 1: Business Data Cleaning, Validation & Excel Reporting
Dataset: raw_orders.xlsx (932 rows, 21 columns)
Student: sonketsarkar | ID: 2511451
"""

import pandas as pd
import numpy as np
import os
from datetime import datetime

BASE   = os.path.dirname(os.path.abspath(__file__))
ROOT   = os.path.join(BASE, '..')
DATA   = os.path.join(ROOT, 'data',    'raw_orders.xlsx')
OUT_C  = os.path.join(ROOT, 'outputs', 'cleaned_data')
OUT_R  = os.path.join(ROOT, 'outputs', 'reports')
os.makedirs(OUT_C, exist_ok=True)
os.makedirs(OUT_R, exist_ok=True)

# ── TASK 1: Load raw data ─────────────────────────────────────────────────────
print("=" * 60)
print("Task 1: Loading raw data")
df = pd.read_excel(DATA, sheet_name='raw_orders')
df_raw = df.copy()
print(f"  Rows: {len(df)} | Columns: {len(df.columns)}")
print(f"  Missing values:\n{df.isnull().sum()[df.isnull().sum()>0]}")

log = []  # cleaning log entries

# ── TASK 2: Clean text fields ─────────────────────────────────────────────────
print("\nTask 2: Cleaning text fields")

text_cols = ['category', 'segment', 'region', 'ship_mode', 'order_status',
             'payment_status', 'sub_category', 'city', 'state']

for col in text_cols:
    if col in df.columns:
        before = df[col].value_counts(dropna=False).to_dict()
        df[col] = df[col].astype(str).str.strip().str.title()
        # Collapse extra internal spaces
        df[col] = df[col].str.replace(r'\s+', ' ', regex=True)
        # Restore NaN
        df.loc[df[col] == 'Nan', col] = np.nan

# Fix common typo variants that title-case doesn't fully resolve
cat_map = {'Office  Supplies': 'Office Supplies'}
df['category'] = df['category'].replace(cat_map)
seg_map = {'Small  Business': 'Small Business'}
df['segment']  = df['segment'].replace(seg_map)
ship_map = {'Standard  Class': 'Standard Class'}
df['ship_mode'] = df['ship_mode'].replace(ship_map)

n_fixed = (df_raw['category'] != df['category']).sum()
print(f"  Text fields standardised. Category variants fixed: {n_fixed}")
log.append(['Task 2', 'Text field standardisation', f'{n_fixed} value corrections across text columns'])

# ── TASK 3: Parse & validate dates ───────────────────────────────────────────
print("\nTask 3: Validating dates")

DATE_FORMATS = ['%d %b %Y', '%m/%d/%Y', '%d/%m/%Y', '%d-%m-%Y',
                '%Y-%m-%d', '%d %B %Y', '%B %d, %Y']

def parse_date(val):
    if pd.isna(val): return pd.NaT
    s = str(val).strip()
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(s, fmt)
        except:
            continue
    return pd.NaT

df['order_date_clean'] = df['order_date'].apply(parse_date)
df['ship_date_clean']  = df['ship_date'].apply(parse_date)

bad_dates = df['order_date_clean'].isna().sum()
print(f"  Unparseable order_dates: {bad_dates}")

# Flag ship_date earlier than order_date
df['date_sequence_flag'] = (
    df['ship_date_clean'].notna() &
    df['order_date_clean'].notna() &
    (df['ship_date_clean'] < df['order_date_clean'])
)
print(f"  ship_date before order_date (flagged): {df['date_sequence_flag'].sum()}")
log.append(['Task 3', 'Date parsing', f'{bad_dates} unparseable dates; {df["date_sequence_flag"].sum()} reversed date sequences flagged'])

# ── TASK 4: Handle duplicates ─────────────────────────────────────────────────
print("\nTask 4: Handling duplicates")
exact_dups = df.duplicated().sum()
df = df.drop_duplicates()
# Flag conflicting order_id duplicates (same ID, different data)
conflict_ids = df[df.duplicated(subset=['order_id'], keep=False)]['order_id'].unique()
df['conflicting_duplicate_flag'] = df['order_id'].isin(conflict_ids)
print(f"  Exact duplicates removed: {exact_dups}")
print(f"  Conflicting order_id duplicates flagged: {df['conflicting_duplicate_flag'].sum()}")
log.append(['Task 4', 'Duplicate removal', f'{exact_dups} exact duplicates removed; {df["conflicting_duplicate_flag"].sum()} conflicting IDs flagged'])

# ── TASK 5: Apply business rules ─────────────────────────────────────────────
print("\nTask 5: Applying business rules")

# Missing region → fill Unknown
missing_region = df['region'].isna().sum()
df['region'] = df['region'].fillna('Unknown')

# Missing ship_mode → fill Unknown
missing_ship = df['ship_mode'].isna().sum()
df['ship_mode'] = df['ship_mode'].fillna('Unknown')

# Missing discount → treat as 0 if other sales fields valid
df['discount'] = pd.to_numeric(df['discount'], errors='coerce')
missing_discount = df['discount'].isna().sum()
df.loc[df['discount'].isna() & df['sales'].notna(), 'discount'] = 0.0

# Flag negative or high discounts
df['discount'] = pd.to_numeric(df['discount'], errors='coerce')
df['discount_flag'] = (df['discount'] < 0) | (df['discount'] > 0.70)
print(f"  Missing region filled: {missing_region} | Missing ship_mode filled: {missing_ship}")
print(f"  Missing discount filled as 0: {missing_discount} | Flagged discounts: {df['discount_flag'].sum()}")
log.append(['Task 5', 'Business rules', f'region/ship_mode/discount filled; {df["discount_flag"].sum()} discount flags'])

# ── TASK 6: Calculated fields ─────────────────────────────────────────────────
print("\nTask 6: Creating calculated fields")

df['sales']    = pd.to_numeric(df['sales'],    errors='coerce')
df['cost']     = pd.to_numeric(df['cost'],     errors='coerce')
df['profit']   = pd.to_numeric(df['profit'],   errors='coerce')
df['quantity'] = pd.to_numeric(df['quantity'], errors='coerce')

df['calculated_sales']  = (df['sales']  * (1 - df['discount'].fillna(0))).round(2)
df['calculated_profit'] = df['profit'].round(2)
df['profit_margin']     = np.where(df['sales'] > 0, (df['profit'] / df['sales'] * 100).round(2), np.nan)
df['shipping_delay_days'] = (df['ship_date_clean'] - df['order_date_clean']).dt.days
df['order_month']       = df['order_date_clean'].dt.month
df['order_year']        = df['order_date_clean'].dt.year

# Data quality flag
df['data_quality_flag'] = (
    df['date_sequence_flag'] |
    df['discount_flag'] |
    df['conflicting_duplicate_flag'] |
    df['region'].eq('Unknown') |
    df['ship_mode'].eq('Unknown')
)
print(f"  Calculated fields created. Data quality flags raised: {df['data_quality_flag'].sum()}")
log.append(['Task 6', 'Calculated fields', '7 new columns added: calculated_sales, calculated_profit, profit_margin, shipping_delay_days, order_month, order_year, data_quality_flag'])

# ── TASK 7: Data Quality Report ───────────────────────────────────────────────
print("\nTask 7: Creating Data Quality Report")
dq_rows = []
for col in df_raw.columns:
    raw_null = df_raw[col].isna().sum()
    clean_col = df.get(col, pd.Series(dtype=object))
    clean_null = clean_col.isna().sum()
    dq_rows.append({
        'Column': col, 'Raw_Rows': len(df_raw), 'Raw_Missing': raw_null,
        'Raw_Missing_%': round(raw_null / len(df_raw) * 100, 2),
        'Cleaned_Rows': len(df), 'Clean_Missing': clean_null,
        'Clean_Missing_%': round(clean_null / len(df) * 100, 2),
    })
dq_report = pd.DataFrame(dq_rows)

# ── TASK 8: Pivot Summary Report ─────────────────────────────────────────────
print("\nTask 8: Creating Pivot Summary Report")

# Only completed orders for sales summaries (per business rule)
df_completed = df[df['order_status'] == 'Completed'].copy()
print(f"  Completed orders for summaries: {len(df_completed)}")

pivot_category = df_completed.groupby('category').agg(
    Total_Sales=('sales', 'sum'), Total_Profit=('profit', 'sum'),
    Order_Count=('order_id', 'count'), Avg_Margin=('profit_margin', 'mean')
).round(2).reset_index().sort_values('Total_Sales', ascending=False)

pivot_region = df_completed.groupby('region').agg(
    Total_Sales=('sales', 'sum'), Total_Profit=('profit', 'sum'),
    Order_Count=('order_id', 'count')
).round(2).reset_index().sort_values('Total_Sales', ascending=False)

pivot_segment = df_completed.groupby('segment').agg(
    Total_Sales=('sales', 'sum'), Total_Profit=('profit', 'sum'),
    Order_Count=('order_id', 'count')
).round(2).reset_index().sort_values('Total_Sales', ascending=False)

pivot_ship = df_completed.groupby('ship_mode').agg(
    Total_Sales=('sales', 'sum'), Order_Count=('order_id', 'count'),
    Avg_Delay=('shipping_delay_days', 'mean')
).round(2).reset_index()

# ── TASK 9: Cleaning Log ──────────────────────────────────────────────────────
print("\nTask 9: Writing cleaning log")
log_df = pd.DataFrame(log, columns=['Task', 'Action', 'Details'])

# ── Save all outputs ──────────────────────────────────────────────────────────
# Cleaned CSV
clean_csv = os.path.join(OUT_C, 'cleaned_orders.csv')
df.to_csv(clean_csv, index=False)

# Excel report
excel_path = os.path.join(OUT_R, 'data_cleaning_report.xlsx')
with pd.ExcelWriter(excel_path, engine='openpyxl') as writer:
    df.to_excel(writer, sheet_name='Cleaned_Orders', index=False)
    dq_report.to_excel(writer, sheet_name='Data_Quality_Report', index=False)
    pivot_category.to_excel(writer, sheet_name='Pivot_Category', index=False)
    pivot_region.to_excel(writer, sheet_name='Pivot_Region', index=False)
    pivot_segment.to_excel(writer, sheet_name='Pivot_Segment', index=False)
    pivot_ship.to_excel(writer, sheet_name='Pivot_ShipMode', index=False)
    log_df.to_excel(writer, sheet_name='Cleaning_Log', index=False)

print(f"\n✅ Outputs saved:")
print(f"   {clean_csv}")
print(f"   {excel_path}")

print("\n── Summary ──")
print(f"  Raw rows          : {len(df_raw)}")
print(f"  After cleaning    : {len(df)}")
print(f"  Exact dups removed: {exact_dups}")
print(f"  Data quality flags: {df['data_quality_flag'].sum()}")
print(f"  Completed orders  : {len(df_completed)}")
