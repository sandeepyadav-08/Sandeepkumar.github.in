# Ecommerce Sales Analytics — Pandas Project

An end-to-end **Data Cleaning and Exploratory Data Analysis (EDA)** project using Python and Pandas on an ecommerce sales dataset.

## 1. Problem Statement

Ecommerce order data can contain missing customer and payment information, inconsistent discount values, and multiple business metrics that are difficult to understand from raw records alone.

The goal of this project is to prepare the dataset for reliable analysis, validate key sales calculations, and turn order-level data into useful business summaries about sales, profit, customers, products, categories, locations, channels, and order performance.

## 2. Project Objectives

- Inspect the dataset structure, data types, missing values, and duplicate records.
- Handle missing values without unnecessarily discarding order records.
- Validate Sales, Discount Amount, and Net Sales calculations.
- Create a cleaned Excel dataset for further analysis.
- Analyze sales and profit from different business dimensions.
- Examine monthly trends, customer and product performance, and order outcomes.
- Identify potential outliers and summarize business insights.

## 3. Dataset

- Source file: `Ecommerce_Sales_Analytics_Raw_Data.xlsx`
- Records: **3,000**
- Columns: **19**
- Data format: Excel workbook

The raw dataset is included in this project folder. The cleaning script generates `Ecommerce_Sales_Analytics_Cleaned.xlsx` when it is run locally.

## 4. Tools and Libraries

- Python
- Pandas
- openpyxl (Excel file support)
- pathlib (portable file paths)

## 5. Data Cleaning and Data Quality Checks

The script `proper project pandas.py` performs these steps:

1. Loads the raw Excel dataset from the project folder using a path relative to the script.
2. Inspects sample records, dataset dimensions, column names, data types, and missing values.
3. Fills missing `Customer_Name` values using the first available name for the same `Customer_ID`.
4. Replaces missing `Discount` values with `0`.
5. Replaces missing `Payment_Mode` values with `Unknown`.
6. Checks for duplicate rows.
7. Reviews unique values in key categorical columns and descriptive statistics for numerical columns.
8. Validates `Sales = Quantity × Unit_Price`.
9. Checks whether `Discount_Amount` agrees with `Sales × Discount`; adjusts inconsistent discount rates using the recorded discount amount.
10. Validates `Net_Sales = Sales − Discount_Amount`.
11. Checks for zero or negative profit.
12. Removes temporary validation columns and exports the cleaned data to `Ecommerce_Sales_Analytics_Cleaned.xlsx`.

### Problems addressed

- Missing customer names could leave customer records incomplete. Existing customer IDs were used to fill names where a matching name was available.
- Missing discount values could interfere with calculations. These were treated as zero discounts.
- Missing payment methods could make payment summaries incomplete. These were labelled `Unknown` rather than guessed.
- Some discount rates did not agree with the recorded discount amounts. The script checked and corrected the rates using the recorded discount amount.
- Sales and net sales calculations were checked so inconsistencies could be detected.
- Duplicate rows were checked; the script reports the count rather than silently deleting records.

## 6. Exploratory Data Analysis (EDA)

The script `02_eda_analysis.py` reads the cleaned workbook and analyzes:

### Overall business performance
- Total orders and unique customers
- Total sales, net sales, and profit
- Average order value and overall profit margin
- Total quantity sold

### Sales and profit comparisons
- Category-wise sales and profit
- City-wise sales and profit
- Sales-channel-wise sales and profit
- Payment-mode-wise sales and profit
- Customer-segment-wise sales and profit
- Order-status-wise sales

### Time-based trends
- Monthly sales
- Monthly profit
- Monthly order trend
- Monthly unique-customer trend

### Customer and product performance
- Top 10 customers by net sales
- Top 10 products by profit
- Top 10 cities by sales

### Order fulfilment
- Delivered, cancelled, and returned order counts
- Delivery rate, cancellation rate, and return rate

### Deeper analysis and checks
- Profit margin by category
- Average discount by category
- Correlation between selected numerical fields
- Descriptive statistical summary
- Potential outliers using the IQR method

**Outlier handling:** The project identifies potential outliers for review. It does not automatically remove them.

## 7. Key Results

The project analysis produced these overall figures:

| Metric | Result |
|---|---:|
| Total orders | 3,000 |
| Unique customers | 850 |
| Total sales | 10,424,460 |
| Net sales | 9,831,054.95 |
| Total profit | 1,638,042.95 |

These are aggregate results from the dataset used during project development. Detailed category, city, channel, product, and monthly findings are calculated by the EDA script when it runs.

## 8. Business Questions This Project Helps Answer

- Which product category generates the highest sales and profit?
- Which cities and sales channels contribute most to sales?
- Which payment methods and customer segments generate sales?
- How do sales, profit, orders, and customers change month by month?
- Which customers generate the highest net sales?
- Which products generate the highest profit?
- What proportion of orders are delivered, cancelled, or returned?
- Are there unusually high or low values that need further investigation?

## 9. Project Workflow

```text
Raw Excel Dataset
       |
       v
Data Inspection and Cleaning
       |
       v
Sales / Discount / Net Sales Validation
       |
       v
Cleaned Excel Dataset
       |
       v
Exploratory Data Analysis
       |
       v
Business Summaries and Insights
```

## 10. Project Structure

```text
Ecommerce-Sales-Analytics/
|
|-- proper project pandas.py
|-- 02_eda_analysis.py
|-- Ecommerce_Sales_Analytics_Raw_Data.xlsx
|-- Ecommerce_Sales_Analytics_Cleaned.xlsx  (generated after cleaning)
|-- README.md
```

## 11. How to Run the Project

### Install dependencies

```bash
pip install pandas openpyxl
```

### Run the cleaning script first

Keep `Ecommerce_Sales_Analytics_Raw_Data.xlsx` in the same folder as the scripts, then run:

```bash
python "proper project pandas.py"
```

This creates `Ecommerce_Sales_Analytics_Cleaned.xlsx`.

### Run the EDA script

After the cleaned workbook has been generated, run:

```bash
python "02_eda_analysis.py"
```

Run the cleaning script before EDA because the EDA script uses the cleaned workbook.

## 12. Notes and Limitations

- The scripts use paths relative to their own folder, not a computer-specific Downloads path.
- The cleaned workbook is generated when the cleaning script runs; it may not exist in a fresh clone until then.
- Business insights are calculated from the dataset at runtime. Do not treat an unverified example or assumption as a measured finding.
- The project checks potential outliers but leaves decisions about investigation or treatment to the analyst.
