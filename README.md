# Food Delivery Analytics: Delivery Delays & Operational Performance

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-Data%20Analysis-150458?logo=pandas&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-SQL%20Analysis-4479A1?logo=mysql&logoColor=white)
![Power%20BI](https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?logo=powerbi&logoColor=black)
![Status](https://img.shields.io/badge/Status-Portfolio%20Project-3B2438)

An end-to-end analytics project that investigates delivery delays, cancellations, refunds and operational performance for a food delivery platform. The project uses Python, MySQL and Power BI, and it separates what the data can support from what still requires verification.

---

## Project at a glance

| Item | Detail |
|---|---|
| Project title | Food Delivery Analytics: Delivery Delays & Operational Performance |
| Business problem | Customers are complaining about late deliveries, refunds are rising and restaurant partners are unhappy |
| Dataset | `Data/cleaned_food_delivery_analytics_dataset.csv` |
| Records | 15,000 orders |
| Columns | 30 raw columns, 32 after two derived columns |
| Primary tools | Python (pandas, NumPy, Matplotlib, Seaborn), MySQL, Power BI, DAX |
| Dashboard | 3 pages: Delivery Performance, Operational Performance, Customer and Finance |
| Main deliverable | Business insights and client recommendations, plus a full learning guide |

---

## Business problem

The platform is receiving complaints about late deliveries. Management wants to know:

- How often orders are late.
- Whether delays are concentrated by time, city tier, distance, preparation time, traffic or weather.
- Whether delays are linked to cancellations and refunds.
- Which customer and financial segments are most affected.
- What the operations team should do next.

The analysis treats these as questions to test, not as assumed causes.

---

## Objectives

1. Establish a reliable view of order volume, delivery time and delay frequency.
2. Compare delay rates across time, location and operational conditions.
3. Test whether observed differences are statistically meaningful.
4. Examine the relationship between delays, cancellations and refunds.
5. Translate the findings into practical, prioritised recommendations.
6. Document data limitations so that decisions are not based on unsupported claims.

---

## Key business questions

- What is the overall delay rate, and which denominator should be used?
- How do delivery time and delay rate vary by month, hour, day code and city tier?
- Does delivery distance explain delivery time and reported delays?
- Does restaurant preparation time explain delays?
- Do traffic and weather scores explain delays?
- Do premium customers, promo users or festival periods experience more delays?
- Are delayed orders more likely to be cancelled or refunded?
- Do customer ratings and order values differ between delayed and non-delayed orders?
- What can be recommended now, and what requires more data?

---

## Tools and technologies

| Tool | What it was used for |
|---|---|
| Python 3 | Data loading, quality checks, cleaning, EDA and statistical testing |
| pandas | Data manipulation, grouping, joins, derived columns and validation |
| NumPy | Numeric checks and financial identity validation |
| Matplotlib | Charts in the Python EDA notebook |
| Seaborn | Statistical charts and correlation heatmap |
| SciPy | Chi-square, Mann-Whitney and Spearman tests |
| MySQL | Business analysis queries across four SQL files |
| Power BI | Three-page interactive dashboard |
| DAX | Measures and calculated columns in the Power BI model |
| Microsoft Excel | Initial PivotTable exploration, documented in the Excel results report |
| GitHub | Version control and project presentation |

No other tools are claimed.

---

## Dataset

### Source

- Dataset name: `food_delivery_analytics_dataset.csv`
- Source repository: `https://github.com/Hemanth7l/Food-Delivery-Analytics`
- Licence: not identified in the repository information inspected; requires confirmation before commercial reuse.
- Raw file: `Data/food_delivery_analytics_dataset.csv`
- Analysis file: `Data/cleaned_food_delivery_analytics_dataset.csv`

### Structure

The raw file contains 15,000 rows and 30 columns. The cleaned file contains the same 15,000 rows and 32 columns. The two added columns are:

- `delivery_time_difference` = `delivery_time_minutes` - `estimated_delivery_time`
- `calculated_delay_flag` = `delivery_time_difference > 0`

The dataset has one row per order. All 15,000 `order_id` values are unique. There are no duplicate order IDs after cleaning.

### Important column distinction

| Column | Meaning | What it is not |
|---|---|---|
| `delivery_time_minutes` | Actual delivery duration | Not a timestamp |
| `estimated_delivery_time` | Estimated delivery duration | Not a promised clock time |
| `delivery_time_difference` | Actual minus estimated duration | Positive means later than estimate |
| `delayed_delivery_flag` | Supplied delay indicator | Not the same as "actual > estimated" |
| `calculated_delay_flag` | Actual > estimated | A broad, analyst-created flag |

The supplied `delayed_delivery_flag` behaves like a threshold flag: every flagged order has a difference of at least 11 minutes, and every unflagged order has a difference of 10 minutes or less. The calculated flag is much broader: 47.77% of orders took longer than estimated. This difference is central to the analysis and is explained in the insights report.

### Missing values

The raw file has exactly 150 missing values in each of three columns:

- `delivery_partner_rating`
- `customer_rating`
- `tip_amount`

The same 150 rows are affected. The cleaning notebook imputes each column with its mean. This preserves the column mean but compresses variance and creates a financial-side effect: the imputed tip is added to the calculated amount while the recorded `final_amount_paid` is unchanged. As a result, 150 rows no longer satisfy the financial identity exactly. For the other 14,850 rows, the identity `order_value + delivery_fee - discount_amount + tip_amount = final_amount_paid` holds to floating-point tolerance.

---

## Repository structure

```text
Food_Delivery/
|-- Data/
|   |-- food_delivery_analytics_dataset.csv
|   `-- cleaned_food_delivery_analytics_dataset.csv
|-- Notebooks/
|   |-- 04_Data_Quality_Assessment.ipynb
|   |-- 05_Data_Cleaning_and_Preparation.ipynb
|   `-- 06_Python_EDA_and_Statistical_Analysis.ipynb
|-- PowerBI/
|   `-- Food_Delivery_Analytics.pbix
|-- Reports/
|   |-- 01_Business_Understanding.md
|   |-- 02_Dataset_Discovery_and_Initial_Exploration.md
|   |-- 03_Food_Delivery_Analytics_Excel_Results_Report.pdf
|   `-- 04_SQL_Business_Analysis_Results.docx
|-- Screenshots/
|   |-- Delivery_Performance_Overview.jpg
|   |-- Operational_Performance_Analysis.jpg
|   `-- Customer_and_Financial_Analysis.jpg
|-- Sql/
|   |-- 01_Data_Validation_and_Delivery_Performance.sql
|   |-- 02_Time_and_City_Analysis.sql
|   |-- 03_Operational_and_Customer_Analysis.sql
|   `-- 04_Financial_and_Refund_Analysis.sql
|-- README.md
|-- Business_Insights_and_Client_Recommendations.docx
|-- Business_Insights_and_Client_Recommendations.pdf
|-- Food_Delivery_Analytics_Complete_Project_Learning_Guide.docx
`-- Food_Delivery_Analytics_Complete_Project_Learning_Guide.pdf
```

---

## Dashboard

The Power BI report contains three pages. It uses a single flat table, no relationships and no slicers. Navigation is handled with page-navigator buttons.

### 1. Delivery Performance

![Delivery Performance Overview](Screenshots/Delivery_Performance_Overview.jpg)

**Purpose:** Give an executive view of order volume, delay rate, cancellation rate, refund rate and average delivery time, then show how delay varies by month, hour and city tier.

**Headline values**

| KPI | Value |
|---|---|
| Total orders | 15,000 |
| Delay rate card | 0.09, displayed from 9.47% |
| Cancellation rate | 13.35% |
| Refund rate | 4.12% |
| Average delivery time | 94.14 minutes |
| City-tier delay chart | 10.78%, 10.46%, 11.23% |
| Order status donut | 11,380 remaining, 2,003 cancelled, 1,234 delayed, 383 refunded |

The city-tier chart uses a different delay definition from the KPI card. Its numerator includes delayed orders that were also cancelled, while its denominator excludes cancellations. The corrected non-cancelled delay rates are 9.42%, 9.20% and 9.68%. The difference is documented in the reconciliation section.

### 2. Operational Performance

![Operational Performance Analysis](Screenshots/Operational_Performance_Analysis.jpg)

**Purpose:** Show how delivery time and reported delay vary with distance, preparation time, traffic, weather, partner experience and delivery efficiency.

**Headline values**

| KPI | Value |
|---|---|
| Average delivery time | 94.14 minutes |
| Average distance | 20.13 km |
| Average delivery efficiency score | 59.17 |
| Average preparation time | 32.75 minutes |
| Average delivery time, 0-2 km | 46.40 minutes |
| Average delivery time, above 15 km | 112.95 minutes |

The distance chart is the clearest operational pattern: average delivery time rises steadily with distance. The traffic and weather scatter plots show only weak relationships. The partner-experience chart is close to flat. The efficiency score has a strong negative relationship with delivery time, but its definition is not documented, so it should not be treated as an independent cause.

### 3. Customer and Finance

![Customer and Financial Analysis](Screenshots/Customer_and_Financial_Analysis.jpg)

**Purpose:** Show order value, customer rating, discounts, delivery fees and tips, then compare customer segments and the financial profile of delayed versus non-delayed orders.

**Headline values**

| KPI | Value |
|---|---|
| Average order value | 113.95 amount units |
| Average customer rating | 3.99 |
| Total discounts | 223,988.72 amount units |
| Average delivery fee | 7.49 amount units |
| Total tips | 188,546.09 amount units |
| Refund rate, delayed orders | 12.61% |
| Refund rate, non-delayed orders | 3.23% |
| Average final amount, delayed | 118.39 amount units |
| Average final amount, non-delayed | 119.16 amount units |

The refund gap is the strongest customer-finance finding. Delayed orders are much more likely to be refunded, but the dataset does not contain refund amounts, so the financial loss from refunds cannot be calculated.

---

## Key insights

### 1. The delay rate is about 9.5%, but the exact denominator matters

- All-order delay rate: 1,420 / 15,000 = 9.47%.
- Non-cancelled order delay rate: 1,234 / 12,997 = 9.49%.
- The two rates are close, so the headline conclusion is stable.
- The dashboard's city, month, premium and promo charts use a mixed measure: all delayed orders divided by non-cancelled orders. That produces rates around 10.5% to 12.5%, which are not directly comparable with the 9.47% KPI card.

**Reliable view:** use 9.47% for all orders or 9.49% for non-cancelled orders. Do not mix the numerator and denominator.

### 2. The supplied delay flag is a threshold flag, not a simple "late" flag

- Flagged orders: 1,420.
- Minimum difference among flagged orders: 11 minutes.
- Maximum difference among unflagged orders: 10 minutes.
- Orders 1 to 10 minutes late but not flagged: 5,745.
- Orders more than 0 minutes late: 7,165, or 47.77%.

The flag is therefore best described as "11 or more minutes later than estimate". The calculated flag is a broader diagnostic. Neither should be presented as a customer complaint count, because the dataset does not contain complaint records.

### 3. Delivery distance is the strongest operational correlate of delivery time

- Pearson correlation with delivery time: 0.864.
- Spearman correlation: 0.871.
- Distance explains about 74.6% of the variance in delivery time in a simple linear sense.
- Average delivery time rises from 46.40 minutes for 0-2 km to 112.95 minutes for above 15 km.

However, the reported delay rate rises only modestly, from 6.03% to 9.76% on the non-cancelled denominator. Long distances make deliveries longer, but the estimates already absorb much of that effect. Distance is a planning issue, not automatically a delay-flag issue.

### 4. Preparation time matters for duration, but not strongly for the reported delay flag

- Average preparation time: 32.75 minutes.
- Correlation with delivery time: 0.394.
- Simple R-squared: about 15.5%.
- Non-cancelled delay rate by preparation band: 9.20%, 9.47%, 8.82%, 9.53% and 9.90%.

The pattern is weak and not monotonic. Preparation time is worth monitoring, but the data does not support blaming it as the main cause of reported delays.

### 5. Traffic and weather scores show weak associations

- Traffic score vs delivery time: Pearson 0.163, Spearman 0.152.
- Weather score vs delivery time: Pearson 0.136, Spearman 0.129.
- Delay status by traffic score: chi-square p = 0.825 across 91 sparse categories. Treat as a rough check, not a definitive test.
- Delay status by weather score: chi-square p = 0.174 across 101 sparse categories. Treat as a rough check, not a definitive test.

Higher scores are associated with somewhat longer deliveries, but the relationship is weak and the score definitions are undocumented. These variables are not strong enough, on their own, to justify an operational rule.

### 6. City tier, festival periods, premium status and promo use are not statistically significant

| Comparison | Delay rate | p-value | Interpretation |
|---|---|---|---|
| City tier 1 / 2 / 3 | 9.42% / 9.20% / 9.68% | 0.462 | No meaningful difference |
| Festival or weekend vs not | 9.39% vs 9.52% | 0.985 | Essentially identical |
| Premium vs non-premium | 10.03% vs 9.28% | 0.294 | Slightly higher for premium, not significant |
| Promo vs no promo | 9.44% vs 9.54% | 0.637 | Essentially identical |

These are useful for segmentation and monitoring, but not for claiming that one group is disadvantaged.

### 7. Refunds are strongly associated with the supplied delay flag

- Delayed orders refunded: 179 / 1,420 = 12.61%.
- Non-delayed orders refunded: 439 / 13,580 = 3.23%.
- Odds ratio: about 4.32.
- Chi-square p-value: 1.27e-63.

This is the strongest association in the project. It is still an association, not proof that delay causes refunds. The dataset does not include refund reasons.

### 8. Most refunds are not linked to the supplied delay flag

- Total refunds: 618.
- Refunds among delayed orders: 179.
- Refunds among non-delayed orders: 439.
- Share of refunds not flagged as delayed: 71.0%.

A refund-reduction strategy that only targets flagged delays would miss most refunds. Refund reasons and refund amounts are needed before designing a full solution.

### 9. Cancellation is not associated with the supplied delay flag

- Cancellation rate among delayed orders: 13.10%.
- Cancellation rate among non-delayed orders: 13.38%.
- Chi-square p-value: 0.798.

Cancellations are a separate operational problem. The data does not support the claim that delays are driving cancellations.

### 10. Customer ratings do not differ materially by delay status

- Delayed orders: 4.01 average rating.
- Non-delayed orders: 3.99 average rating.
- Mann-Whitney p-value: 0.632.

This is counterintuitive, but it is what the data shows. The rating scale and collection process are undocumented, so the result should be reported with caution.

### 11. Financial differences between delayed and non-delayed orders are small

| Metric | Delayed | Non-delayed |
|---|---|---|
| Average order value | 113.60 | 113.99 |
| Average final amount | 118.39 | 119.16 |
| Average tip | 12.60 | 12.57 |

Delayed orders do not have materially higher order values. The dataset does not contain refund amounts, delivery cost per order or compensation cost, so a net financial impact cannot be calculated.

---

## Recommendations

| Priority | Recommendation | Evidence | Expected outcome | Data needed |
|---|---|---|---|---|
| High | Standardise the delay definition | Two dashboard measures produce 9.47% and 10.93%; corrected eligible rate is 9.49% | One number for management and one for operations | None |
| High | Fix the delay measure in Power BI | City chart 10.78% vs corrected 9.42% | Charts become comparable | None |
| High | Use distance-aware ETA and dispatch rules | Distance correlation 0.864; 46.40 vs 112.95 minutes | Better planning and fewer avoidable late deliveries | Route and dispatch data |
| High | Build a refund triage process for delayed orders | Refund rate 12.61% vs 3.23% | Faster handling and fewer repeat complaints | Refund reason, amount and cost |
| Medium | Monitor peak hours, especially 22:00 and 13:00 | Observed delay rates 12.25% and 10.79% on all orders | Targeted staffing pilot | Hourly staffing and capacity |
| Medium | Track preparation time by partner or restaurant | Correlation 0.394; weak delay pattern | Identify slow partners without over-penalising | Restaurant and partner IDs |
| Medium | Add slicers and denominator labels | Dashboard has no slicers; charts use mixed denominators | Better self-service analysis | None |
| Medium | Fix the SQL import | SQL result tables sum to 11,099 rows, not 15,000 | Reproducible SQL results | Re-import and type correction |
| Future | Collect refund amounts, reasons and costs | Not available in the dataset | True financial impact and ROI | Finance and customer service data |
| Future | Collect restaurant and partner identifiers | Not available | Partner-level accountability | Operations master data |
| Future | Validate traffic and weather score definitions | Definitions undocumented; weak associations | Better operational modelling | Data dictionary and source systems |

---

## Data quality and reconciliation

This project deliberately records contradictions rather than hiding them.

### 1. Power BI delay measures

The model contains three related measures:

- `Delay_rate` = delayed orders / all orders = 1,420 / 15,000 = 9.47%. This drives the KPI card.
- `Delay Percentage` = distinct delayed orders / distinct non-cancelled orders = 1,420 / 12,997 = 10.93%. This drives the city and month charts.
- `Delay_Percentage` = delayed orders / eligible orders = 10.93%. This drives the preparation-time and partner-experience charts.

The chart measure is not a valid eligible-order delay rate because the numerator includes delayed orders that were also cancelled, while the denominator removes cancellations. The corrected eligible-order rate is 1,234 / 12,997 = 9.49%.

### 2. SQL results document

The four SQL scripts are structurally sound, but the stored outputs in `Reports/04_SQL_Business_Analysis_Results.docx` do not match the full dataset:

- Every monthly, traffic, weather, efficiency and loyalty table sums to 11,099 rows, not 15,000.
- The delay and refund percentage columns show 0.00 because the boolean flags appear to have been imported as text, so comparisons such as `delayed_delivery_flag = 1` do not match.
- The flag-combination table also sums to 11,099 rows.

**Reliable sources:** the cleaned CSV, the Python notebooks and the Power BI model all use 15,000 rows. The SQL outputs should be regenerated after a clean import and explicit boolean casting.

### 3. Excel results report

`Reports/03_Food_Delivery_Analytics_Excel_Results_Report.pdf` describes itself as a reconstructed record of the initial Excel exploration. The workbook itself is not in the project folder. Most of its counts were verified against the CSV: total orders, delayed orders, cancellations, refunds, city tiers, hourly order volumes, distance delayed counts and preparation-time cancellation counts.

Two parts are explicitly limited in the PDF:

- The hourly delayed-order sequence is marked as an unverified transcription and is not used.
- The monthly table is partial and covers only the first six months.

The PDF is therefore useful as a record of the Excel stage, not as an authoritative source for rates or full-year trends. The cleaned CSV and Python notebooks are the reliable source.

### 4. Missing values and financial identity

- 150 rows have missing partner rating, customer rating and tip.
- Mean imputation was used.
- The financial identity holds for all 14,850 non-missing rows.
- The 150 imputed rows produce a maximum difference of 12.43 amount units between the calculated and recorded final amount.
- The "99% match" reported in the cleaning notebook is therefore an artefact of imputation, not a data-entry error.

### 5. Weekday coverage

- `order_day_of_week` has only six values, 1 to 6.
- Code 1 contains 4,306 orders, or 28.7% of all orders.
- The other codes contain roughly 2,100 orders each.
- The dataset does not document which day each code represents.

Day-of-week comparisons should be treated as exploratory.

### 6. Source repository differences

The source repository README reports different headline counts from the CSV used here. The CSV is the authoritative file for this analysis. The differences are recorded in the project reports and are not silently overwritten.

---

## Limitations

- No restaurant ID, restaurant name or delivery partner ID.
- No customer ID, so repeat-customer behaviour cannot be measured.
- No city, neighbourhood or postcode.
- No full timestamp, only hour, day code and month.
- No refund amount, refund reason or compensation cost.
- No delivery cost per order.
- No complaint records, so the supplied delay flag is not a complaint count.
- No documented definition for city tiers, traffic scores, weather scores or the efficiency score.
- The dataset appears bounded and curated; generalisation to a live platform requires validation.
- All findings are observational. Correlation is not causation.
- The SQL outputs are based on an incomplete 11,099-row import and should not be used for final rates.
- The dashboard has no slicers and uses two different delay measures.

---

## How to explore the project

1. Read `Reports/01_Business_Understanding.md` for the problem framing.
2. Read `Reports/02_Dataset_Discovery_and_Initial_Exploration.md` for the data inventory.
3. Open the notebooks in order:
   - `Notebooks/04_Data_Quality_Assessment.ipynb`
   - `Notebooks/05_Data_Cleaning_and_Preparation.ipynb`
   - `Notebooks/06_Python_EDA_and_Statistical_Analysis.ipynb`
4. Review the SQL scripts in `Sql/`.
5. Open `PowerBI/Food_Delivery_Analytics.pbix` to inspect the three dashboard pages.
6. Read `Business_Insights_and_Client_Recommendations.pdf` for the decision-focused report.
7. Use `Food_Delivery_Analytics_Complete_Project_Learning_Guide.pdf` for the full walkthrough, code explanations and interview preparation.

### Reproducing the Python analysis

```bash
python -m pip install pandas numpy matplotlib seaborn scipy
jupyter notebook
```

Run the notebooks from the project root so that the relative `Data/...` paths resolve correctly.

### Reproducing the Power BI report

1. Open `PowerBI/Food_Delivery_Analytics.pbix`.
2. The current Power Query source uses a hard-coded local path. Update the source path before refreshing.
3. Refresh the single table.
4. Check the three delay measures before publishing. Use the corrected eligible-order definition described above.

---

## Deliverables

| File | Purpose |
|---|---|
| `README.md` | Project overview, key findings and navigation |
| `Business_Insights_and_Client_Recommendations.docx` | Decision-focused business report |
| `Business_Insights_and_Client_Recommendations.pdf` | Shareable PDF version |
| `Food_Delivery_Analytics_Complete_Project_Learning_Guide.docx` | Detailed private learning guide |
| `Food_Delivery_Analytics_Complete_Project_Learning_Guide.pdf` | Shareable PDF version |
| `PowerBI/Food_Delivery_Analytics.pbix` | Three-page Power BI dashboard |
| `Notebooks/*.ipynb` | Python quality, cleaning and EDA work |
| `Sql/*.sql` | MySQL business analysis queries |
| `Reports/*` | Supporting business, discovery, Excel and SQL reports |

---

## Conclusion

The platform's headline delay rate is about 9.5%, and the result is stable whether all orders or only non-cancelled orders are used. The bigger issues are definitional and operational:

- The supplied delay flag is an 11-minute threshold, while 47.77% of orders missed the estimate by any amount.
- Distance is the strongest correlate of delivery time, but the reported delay rate is fairly flat across distance because estimates already account for much of it.
- Traffic and weather scores are weak correlates, and their definitions are undocumented.
- Refunds are strongly associated with the supplied delay flag, but 71% of refunds are not flagged as delayed.
- Cancellations and customer ratings do not move materially with the supplied delay flag.
- The dashboard and SQL outputs contain reconciliation issues that should be fixed before the numbers are used for performance management.

The recommended next step is not a single big intervention. It is a sequence: fix the definitions, protect the distance-aware ETA, build a refund triage process, run a peak-hour staffing pilot, and collect the missing cost, partner and reason data needed to prove financial impact.

---

*Amounts are shown in dataset units. The source repository README uses a currency label, but the CSV itself has no currency field, so no currency symbol is used in calculations. No refund amount, delivery cost or compensation cost is invented.*
