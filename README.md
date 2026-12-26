# CoffeeLab | When should the morning team be on the floor?
[![View Dashboard](https://img.shields.io/badge/View_Dashboard-00796B?style=for-the-badge&logo=github&logoColor=white)](https://poorani-muthu.github.io/CoffeeLab/)

[Power BI source](case/powerbi/CoffeeLab.pbip) · [SQL](case/coffee.sql) · [Excel analysis](EXCEL.md) · [Workbook](Analyzed%20Coffee%20Shop%20Sales.xlsx)

**Pilot an 8–11 am support shift at Hell’s Kitchen.** The three-hour block selected using January–April data covered 1,625 more recorded sales lines there in May–June than a hypothetical 7–10 am shift. This was the largest difference among the three stores. Keep total paid hours constant and monitor opening queues before expanding.

![Comparison of three-hour staffing windows](case/pilot.png)

## Findings

- **Growth.** January to June revenue rose from $81,677.74 to $166,485.88 (+103.8%). Sales lines more than doubled from 17,314 to 35,352 while revenue per line moved from $4.72 to $4.71.
- **Workload.** 10–11 am was the busiest hour with 18,545 lines over six months. The 8–11 am period accounted for 53,963 of 149,116 lines.
- **Menu.** Coffee and tea contributed 66.74% of the $698,812.33 in recorded sales. Check supplies before peak service.
- **Validation.** SQL evaluated 13 consecutive three-hour windows in each store. Each store selected 8–11 am in January–April. That window also ranked first in May–June. Shift times use local time and exclude the ending hour.

| Store | May–June lines | 8–11 am | 7–10 am | Difference |
|---|---:|---:|---:|---:|
| Astoria | 23,460 | 7,019 | 6,535 | +484 |
| Hell’s Kitchen | 23,365 | 9,490 | 7,865 | +1,625 |
| Lower Manhattan | 22,054 | 8,337 | 8,064 | +273 |
| Total | 68,879 | 24,846 | 22,464 | +2,382 |

The selected block covers 36.07% of test lines. The comparison measures where existing sales occurred. It cannot estimate incremental sales or labour savings. The original Excel analysis had already explored the full period, so the chronological split is a retrospective stability check.

## Test before rollout

Pair comparable weekdays at Hell’s Kitchen and randomise the support shift within pairs. Keep total hours fixed. Measure the 90th percentile wait time across 7–11 am and track abandoned queues, opening delays, sales per paid hour and overtime. Collect baseline variation and size the test before launch. Expand only if service improves without worsening the opening hour or increasing paid hours.

## Reproduce

Run `py -3.11 case/run.py` to rebuild four CSV files and docs/index.html from the included compressed daily store, hour and category counts. The 20 checks include comparisons with the fixed embedded Power BI snapshot. Open case/powerbi/CoffeeLab.pbip in Desktop. The HTML comparison lets you vary the reference start. Power BI uses 7 am throughout.

For a raw rebuild, download [Maven Analytics Coffee Shop Sales](https://mavenanalytics.io/data-playground/coffee-shop-sales), extract Coffee Shop Sales.xlsx, install openpyxl and run `py -3.11 case/extract.py "Coffee Shop Sales.xlsx"` followed by the normal command. The original workbook SHA-256 was 287d06d19f7a832d48f1deea7b149836fb32d591010f060bdcf8d1959653bfe1. All 30,789 grouped counts, quantities and cent values matched the repository's analysed Excel workbook.

Maven Roasters is a fictional NYC retailer. A sales line is a product record. Receipt and customer identifiers, costs, actual staffing, hours of operation and queue times are unavailable. Weekday totals cover more days than weekend totals. Avoid interpreting line counts as shoppers, baskets or all potential demand.

[Download CoffeeLab.pbix](https://raw.githubusercontent.com/poorani-muthu/Sales-Data-Analysis/main/CoffeeLab.pbix)
