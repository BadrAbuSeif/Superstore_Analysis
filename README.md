# Superstore Sales Analysis

Sales analysis of a retail superstore (2015-2018) using Python, Pandas and Matplotlib.

**Data source:** [Superstore Sales Dataset on Kaggle](https://www.kaggle.com/datasets/rohitsahoo/sales-forecasting)

## Project Structure

| File | Description |
|---|---|
| `explore.py` | First look at the data: shape, types, missing values, duplicates |
| `clean.py` | Cleans the data and saves `superstore_clean.csv` |
| `analyze.py` | Summarizes sales and builds the dashboard |
| `sales_dashboard.png` | Output charts |

## Data Cleaning
- Filled 11 missing postal codes (Burlington, Vermont)
- Removed 1 duplicate row (ignoring `Row ID`)
- Converted postal codes to 5-digit text
- Converted order and ship dates to datetime

## Key Insights
- Sales dipped 4.2% in 2016, then grew 30.6% in 2017 and 20.3% in 2018
- September, November and December account for about 43% of sales
- February is the weakest month
- Technology is the top category (36.6%)
- West accounts for 31.4% of sales, South for 17.2%
- Canon imageCLASS 2200 Copier is the top product (about $61.6K, 2.7% of total sales)
- 4 of the top 10 products are binding machines
- Cisco TelePresence reaches the top 10 through a single large sale

## Dashboard
![Sales Dashboard](sales_dashboard.png)

## How to Run
1. Download `train.csv` from the Kaggle link above into the project folder
2. Install the libraries: `pip install pandas matplotlib`
3. Clean the data: `python clean.py`
4. Run the analysis: `python analyze.py`