![Dashboard](Excel%20Dashboard_CSA.png)
# Coffee Shop Sales Analysis (Excel)

An Excel analysis of six months of sales (1 January to 30 June 2023) at three coffee shop locations: Astoria, Hell's Kitchen and Lower Manhattan.

**Data source:** [Maven Analytics Coffee Shop Sales](https://mavenanalytics.io/data-playground/coffee-shop-sales), a fictitious business (Maven Roasters). This is a practice project.

## Business questions

1. How does revenue vary by store and month?
2. When are the busiest hours and days?
3. Which product categories bring in the most revenue?
4. How fast is revenue growing month on month?
5. What does an average day look like?

## Workbook structure

File: `Analyzed_Coffee_Shop_Sales.xlsx`

| Sheet | Contents |
|---|---|
| `Revenue Reports` | Pivot tables, pivot charts and summary metrics |
| `Transactions` | The `Sales` table: 149,116 transaction rows |

**Added columns:** `Revenue` (quantity x unit price), `Month`, `Day`, `Hour` and `Shift` (Morning before 12:00, Afternoon before 17:00, otherwise Evening).

## Reports

- Monthly revenue per store, with a column chart
- Peak sales times: transaction count by hour and weekday, as a heat map
- Revenue and share by product category, with a pie chart
- Month-on-month revenue growth
- Average daily sales by store and month
- Headline averages (per day, month, Monday, coffee line and transaction row)

## Key findings

| Metric | Value |
|---|---|
| Total revenue | $698,812.33 |
| Average revenue per day | $3,860.84 |
| Average transactions per day | about 824 |
| Average items sold per day | about 1,185 |
| Average revenue per month | $116,468.72 |
| Average revenue per transaction row | $4.69 |

- **Growth:** monthly revenue rose from $81,677.74 in January to $166,485.88 in June (about 104%), despite a 6.8% dip in February, a shorter month.
- **Peak hours:** 08:00 to 10:59 accounts for about 36% of transactions.
- **Products:** Coffee (38.6%) and Tea (28.1%) together make up about two thirds of revenue.
- **Stores:** performance is closely matched. Hell's Kitchen leads ($236,511), followed by Astoria ($232,244) and Lower Manhattan ($230,057).

## Suggested actions

- Plan staffing and stock around the 08:00 to 11:00 rush.
- Protect availability of coffee and tea lines.
- Test offers in the quieter hours after 18:00 and measure the effect before rolling them out.

## Excel techniques used

- Excel table with structured references
- `SUMIFS`, `AVERAGEIFS`, `UNIQUE`, `FILTER`, `ROWS`, `TEXT`, `HOUR`, `IF`
- Pivot tables and pivot charts
- Data Model for daily averages
- Conditional formatting (colour scales)

## How to use

1. Open the workbook in Microsoft Excel 365 for Windows (needed for dynamic arrays and the Data Model).
2. After changing the data, choose **Data > Refresh All**.

## Limitations

- Six months of data cannot separate seasonality from underlying growth.
- The data has no costs, so profit and margin are not analysed.
- The data has no customer identifier, so repeat purchases are not analysed.
- Each row is a transaction line as recorded; rows are not grouped into customer baskets.

## Author

Poorani M | [LinkedIn](https://linkedin.com/in/pooranimuthu29) | [GitHub](https://github.com/poorani-muthu)
