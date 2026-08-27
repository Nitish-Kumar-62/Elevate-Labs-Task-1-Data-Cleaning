# Elevate Labs – Task 1: Data Cleaning and Preprocessing

## Dataset
Customer Personality Analysis

## Objective
Clean and preprocess a raw customer dataset so that it is ready for analysis.

## Dataset Summary
- Original rows: 2240
- Original columns: 29
- Exact duplicate rows found: 0
- Missing values in Income before cleaning: 24

## Cleaning Steps
1. Checked missing values using `isnull()`.
2. Checked and removed duplicate rows.
3. Standardized column names to lowercase with underscores.
4. Removed leading/trailing spaces from text values.
5. Converted `dt_customer` to a consistent datetime format.
6. Filled missing `income` values using the median.
7. Saved the cleaned dataset as a CSV file.

## Tools Used
- Python
- Pandas

## Deliverables
- `task1_data_cleaning.py`
- `cleaned_customer_personality_analysis.csv`
- `README.md`
