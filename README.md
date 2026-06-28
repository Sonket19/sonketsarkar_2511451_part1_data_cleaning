# Part 1: Business Data Cleaning, Validation & Excel Reporting

**Assignment:** Final Capstone Project – Business Analytics
**Student:** sonketsarkar
**Student ID:** 2511451
**Part:** 1 of 4

---

## 1. Assignment Title
Business Data Cleaning, Validation & Excel Reporting

## 2. Business Problem Summary
A retail business has accumulated order transaction data containing inconsistencies, duplicates, invalid entries, and mixed date formats across multiple fields. The goal is to implement a systematic data cleaning pipeline that transforms raw messy data into a reliable analysis-ready dataset with full documentation of every transformation applied.

## 3. Dataset Used
- **Source:** Google Drive (provided by instructor)
- **File:** `raw_orders.xlsx` placed in `data/` folder
- **Records:** 932 order transactions across 21 columns
- **Key fields:** order_id, order_date, ship_date, customer_id, customer_name, segment, region, state, city, category, sub_category, product_name, ship_mode, quantity, unit_price, discount, sales, cost, profit, payment_status, order_status

## 4. Tools Used
- **Python 3.9+**
- **pandas** – data manipulation and cleaning
- **numpy** – numerical operations
- **openpyxl** – Excel report generation

## 5. Steps Performed

| Task | Description |
|------|-------------|
| Task 1 | Load raw data – inspect shape, columns, missing values |
| Task 2 | Clean text fields – standardise category, segment, region, ship_mode, order_status |
| Task 3 | Validate dates – parse 10+ mixed formats, flag ship_date before order_date |
| Task 4 | Handle duplicates – remove 20 exact duplicates, flag 24 conflicting order IDs |
| Task 5 | Apply business rules – fill missing region/ship_mode, handle invalid discounts |
| Task 6 | Create calculated fields – calculated_sales, profit_margin, shipping_delay_days, order_month, order_year, data_quality_flag |
| Task 7 | Generate Data Quality Report – per-column missing value stats |
| Task 8 | Create Pivot Summary Report – completed orders only, by category/region/segment/ship_mode |
| Task 9 | Write Cleaning Log – documented all transformations |

## 6. Key Outputs

| Output File | Description |
|-------------|-------------|
| `outputs/cleaned_data/cleaned_orders.csv` | Final cleaned dataset |
| `outputs/reports/data_cleaning_report.xlsx` | Excel workbook with all pivot sheets |
| `outputs/reports/cleaning_log.csv` | Cleaning log with all actions taken |

## 7. Business Insights
- 20 exact duplicate rows removed; 24 conflicting order IDs flagged
- 22 ship dates found earlier than order date and flagged
- 16 negative discounts flagged as invalid
- Missing region (26 rows) and ship_mode (22 rows) filled as Unknown
- 604 completed orders used for pivot summaries per business rules
- Technology and Furniture are the top revenue-generating categories

## 8. Assumptions Made
- Duplicate detection uses all columns for exact match
- Missing discount treated as 0 only when all other sales fields are valid
- Only Completed orders included in sales pivot summaries
- ship_date before order_date treated as a data quality flag, not removed
- Missing region and ship_mode filled as Unknown and flagged in quality report

## 9. Screenshots
Screenshots are in the `screenshots/` folder showing terminal output for each task.

## Folder Structure
## How to Run
```bash
pip install pandas numpy openpyxl
python scripts/data_cleaning.py
```
