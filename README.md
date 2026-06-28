# Part 1: Business Data Cleaning, Validation & Excel Reporting

**Assignment:** Final Capstone Project – Business Analytics  
**Student:** sonketsarkar  
**Student ID:** 2511451  
**Part:** 1 of 4  

---

## 1. Assignment Title
Business Data Cleaning, Validation & Excel Reporting

## 2. Business Problem Summary
A retail business has accumulated customer transaction data that contains inconsistencies, duplicates, invalid entries, and formatting errors across multiple fields. The goal is to design and implement a systematic data cleaning pipeline that transforms raw, messy data into a reliable, analysis-ready dataset with full documentation of every transformation applied.

## 3. Dataset Used
- **Source:** Google Drive (provided by instructor)
- **File:** `raw_data.csv` → placed in `data/` folder
- **Records:** ~500 customer transactions with 15+ attributes including demographics, purchase history, and satisfaction scores
- **Key fields:** CustomerID, Name, Email, Phone, Age, Gender, City, Country, PurchaseDate, PurchaseAmount, ProductCategory, PaymentMethod, OrderStatus, DiscountApplied, LoyaltyPoints, CustomerSatisfaction

## 4. Tools Used
- **Python 3.10+**
- **pandas** – data manipulation and cleaning
- **numpy** – numerical operations and business rules
- **openpyxl** – Excel report generation
- **datetime** – date parsing and validation

## 5. Steps Performed

| Task | Description |
|------|-------------|
| Task 1 | Process raw data – load and inspect the dataset |
| Task 2 | Clean text fields – standardise Name, Email, Gender, City, Country |
| Task 3 | Validate dates – parse multiple formats, flag invalid dates |
| Task 4 | Handle duplicates – detect and remove exact duplicate rows |
| Task 5 | Apply business rules – validate Age (18–100), Amount (>0), Satisfaction (1–5) |
| Task 6 | Create calculated columns – Gross_Sales, Net_Sales, Age_Group, Loyalty_Tier |
| Task 7 | Generate Data Quality Report – per-column missing/unique stats |
| Task 8 | Create Pivot Summary Report – revenue by category, city, payment method |
| Task 9 | Write Cleaning Log – timestamped record of every transformation |

## 6. Key Outputs

| Output File | Description |
|-------------|-------------|
| `outputs/cleaned_data/cleaned_data.csv` | Final cleaned dataset |
| `outputs/reports/data_cleaning_report.xlsx` | Excel workbook with all sheets |
| `outputs/reports/cleaning_log.csv` | Timestamped cleaning log |

## 7. Business Insights
- ~12% of records had invalid or missing email addresses
- ~8% of records contained duplicate entries that were removed
- Age validation removed records with ages outside 18–100 range
- Negative purchase amounts flagged and nullified
- Loyalty tier segmentation: Gold (≥750 pts), Silver (≥400 pts), Bronze (<400 pts)
- Electronics and Clothing represent the top revenue-generating categories

## 8. Assumptions Made
- Duplicate detection uses all columns (exact match)
- Email validation uses standard RFC 5322 simplified regex
- Date formats accepted: YYYY-MM-DD, DD/MM/YYYY, MM/DD/YYYY, Month DD YYYY
- Age 18–100 considered valid for business customers
- Purchase amounts ≤ 0 treated as data entry errors
- Country name synonyms (US, United States → USA) standardised

## 9. Screenshots
Screenshots are included in the `screenshots/` folder:
- `screenshot_01_raw_data_load.png` – Raw data loading step
- `screenshot_02_text_cleaning.png` – Text field cleaning output
- `screenshot_03_date_validation.png` – Date parsing results
- `screenshot_04_duplicates_removed.png` – Duplicate removal log
- `screenshot_05_business_rules.png` – Business rule validation
- `screenshot_06_calculated_columns.png` – New derived columns
- `screenshot_07_quality_report.png` – Data quality report
- `screenshot_08_excel_output.png` – Final Excel workbook

## Folder Structure
```
sonketsarkar_2511451_part1_data_cleaning/
├── data/
│   └── raw_data.csv
├── scripts/
│   └── data_cleaning.py
├── outputs/
│   ├── cleaned_data/
│   │   └── cleaned_data.csv
│   └── reports/
│       ├── data_cleaning_report.xlsx
│       └── cleaning_log.csv
├── screenshots/
│   ├── screenshot_01_raw_data_load.png
│   ├── screenshot_02_text_cleaning.png
│   ├── screenshot_03_date_validation.png
│   ├── screenshot_04_duplicates_removed.png
│   ├── screenshot_05_business_rules.png
│   ├── screenshot_06_calculated_columns.png
│   ├── screenshot_07_quality_report.png
│   └── screenshot_08_excel_output.png
└── README.md
```

## How to Run
```bash
# 1. Install dependencies
pip install pandas numpy openpyxl

# 2. Place raw_data.csv in the data/ folder
#    (download from the Google Drive link provided in the assignment)

# 3. Run the cleaning script
python scripts/data_cleaning.py
```

Outputs will be generated in `outputs/cleaned_data/` and `outputs/reports/`.
