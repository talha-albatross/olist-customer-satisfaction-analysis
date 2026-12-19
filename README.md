# Olist: What Drives Customer Dissatisfaction?

An end-to-end analytics project on the Olist Brazilian e-commerce dataset (about 100,000 orders, 2016-2018). Business question: **what is driving unhappy customers, and what should be fixed first?**

**Live dashboard:** https://public.tableau.com/views/OlistDeliveryandCustomerSatisfaction/Dashboard1

## Key findings
- **Late delivery is strongly linked to bad reviews:** late orders average 2.57 stars vs 4.29 on time (gap 1.73, 95% CI 1.69 to 1.77). 46% of late orders get 1 star, vs 6.6% on time.
- **Lateness varies by state:** AL (23.9%) and MA (19.7%) have 2-3x the national late rate (about 8%); SP and RJ have the most late orders by volume.
- **Retention is low:** only 3.1% of customers (2,997 of 96,096) bought twice. A late first order lowers the repeat rate slightly (2.70% vs 3.24%).
- **Growth stalled in 2018:** monthly revenue and new customers both flattened after early 2018.
- **Pitfall avoided:** joining order_items to order_payments directly overstated revenue by about 27%.
- **Delivery got worse in 2018:** the late rate rose from 6.5% of delivered orders in 2017 to 9.2% in 2018 (Excel PivotTable, states with 300+ orders). Cause not tested.

Full findings and recommendations: [`outputs/findings.md`](outputs/findings.md). One-page summary: [`outputs/memo.md`](outputs/memo.md).


## Tools
MySQL (joins, CTEs, window functions) | Python (pandas, matplotlib, scipy) | Excel (formulas, PivotTables, slicer, charts) | Tableau Public | Git

## Project structure
| Folder | Contents |
|---|---|
| `sql/` | SQL queries, from basic SELECT to window functions and cohort analysis |
| `NOTEBOOKS/` | `01_cleaning`, `02_exploration`, `03_statistics` |
| `outputs/` | Clean analysis table, findings, memo |
| `load_data.py` | Loads the nine CSV files into MySQL |
| `outputs/Olist_Excel_Analysis.xlsx` | Excel workbook: KPI formulas, late-rate PivotTable with year slicer, monthly revenue chart |

## Process
1. **Load:** nine CSVs into MySQL with a Python script.
2. **SQL analysis:** revenue, delivery performance, reviews and repeat customers.
3. **Cleaning:** missing dates, 551 duplicate reviews, 610 uncategorised products, and a one-row-per-order analysis table.
4. **Exploration:** seven charts.
5. **Statistics:** t-test, Mann-Whitney, confidence intervals, robustness checks by price band and region, chi-square test on repeat purchase.
6. **Recommendations and dashboard.**

## Data dictionary
- olist_customers_dataset: One row = one customer record with an ID, zip code, city and state.
- olist_geolocation_dataset: One row = one location point with a zip code prefix, latitude, longitude, city and state.
- olist_order_items_dataset: One row = one item inside an order, with its product, seller, price and freight value.
- olist_order_payments_dataset: One row = one payment made on an order, with its payment type, installments and value.
- olist_order_reviews_dataset: One row = one customer review for an order, with a score and optional comment.
- olist_orders_dataset: One row = one order, with its customer, status and purchase and delivery dates.
- olist_products_dataset: One row = one product, with its category, size, weight and photo count.
- olist_sellers_dataset: One row = one seller, with a zip code prefix, city and state.
- product_category_name_translation: One row = one product category, with its Portuguese name and English name.

## Limitations
The data has no costs, marketing spend or seller details, and covers about two years. Results show association, not proven cause.

## Data source
[Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) on Kaggle. The raw CSV files are not included in this repo because of their size.