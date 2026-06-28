# Part 1: Business Data Cleaning, Validation & Excel Reporting

**Student:** sonketsarkar | **ID:** 2511451 | **Part:** 1 of 4

## Business Problem
A retail business has order transaction data with inconsistencies, duplicates, invalid entries, and mixed date formats. Goal is to clean it systematically and produce a validated analysis-ready dataset.

## Dataset
- File: raw_orders.xlsx
- Records: 932 rows, 21 columns
- Fields: order_id, order_date, ship_date, customer_id, customer_name, segment, region, state, city, category, sub_category, product_name, ship_mode, quantity, unit_price, discount, sales, cost, profit, payment_status, order_status

## Tools
Python 3.9, pandas, numpy, openpyxl

## Tasks Completed
| Task | Description |
|------|-------------|
| Task 1 | Load raw data - inspect shape, columns, missing values |
| Task 2 | Clean text fields - standardise category, segment, region, ship_mode, order_status |
| Task 3 | Validate dates - parse 10+ mixed formats, flag ship_date before order_date |
| Task 4 | Handle duplicates - remove 20 exact duplicates, flag 24 conflicting order IDs |
| Task 5 | Apply business rules - fill missing region and ship_mode, flag invalid discounts |
| Task 6 | Create calculated fields - calculated_sales, profit_margin, shipping_delay_days, data_quality_flag |
| Task 7 | Generate Data Quality Report - per-column missing value stats |
| Task 8 | Create Pivot Summary - completed orders only by category, region, segment, ship_mode |
| Task 9 | Write Cleaning Log - all transformations documented |

## Outputs
| File | Description |
|------|-------------|
| outputs/cleaned_data/cleaned_orders.csv | Final cleaned dataset |
| outputs/reports/data_cleaning_report.xlsx | Excel workbook with all pivot sheets |
| outputs/reports/cleaning_log.csv | Cleaning log |

## Key Findings
- 20 exact duplicate rows removed, 24 conflicting order IDs flagged
- 22 ship dates found earlier than order date and flagged
- 16 negative discounts flagged as invalid
- Missing region (26 rows) and ship_mode (22 rows) filled as Unknown per business rules
- 604 completed orders used for pivot summaries
- Technology and Furniture are top revenue categories

## Assumptions
- Missing discount treated as 0 only when all other sales fields are valid
- Only Completed orders included in sales pivot summaries
- ship_date before order_date is flagged but not removed
- Missing region and ship_mode filled as Unknown per the business rules sheet

## How to Run
pip install pandas numpy openpyxl

python scripts/data_cleaning.py
