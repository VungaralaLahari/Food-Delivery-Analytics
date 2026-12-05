# Business Insights and Client Recommendations

**Food Delivery Analytics: Delivery Delays and Operational Performance**

Prepared by: Data Analyst Portfolio Project | Dataset: 15,000 cleaned food delivery orders | December 2026

## Executive summary

- The supplied delay flag marks **1,420 of 15,000 orders (9.47%)**. On non-cancelled orders it is **1,234 of 12,997 (9.49%)**. Both point to roughly one in ten orders being flagged late.
- The flag behaves like an **11-minute threshold**. Another **7,165 orders (47.77%)** took longer than the estimate by any amount, but **5,745** of those were only 1 to 10 minutes late and were not flagged.
- **Distance is the strongest operational correlate of delivery time.** Average duration rises from **46.40 minutes at 0-2 km** to **112.95 minutes above 15 km**, with a correlation of **0.864**.
- **Refunds are strongly associated with the delay flag.** The refund rate is **12.61% for delayed orders** versus **3.23% for non-delayed orders**, an odds ratio of about **4.32**. This is an association, not proof of causation, and **71% of refunds are not linked to a flagged delay**.
- **City tier, premium status, promo use and festival/weekend status are not statistically significant** delay segments. The main business action is to fix the measurement, protect distance-aware planning, and investigate refunds and peak hours.

## 1. The delay number depends on the definition

| Measure | Calculation | Result |
| --- | --- | --- |
| Supplied delay flag, all orders | 1,420 / 15,000 | **9.47%** |
| Supplied delay flag, non-cancelled | 1,234 / 12,997 | **9.49%** |
| Any estimate miss | 7,165 / 15,000 | **47.77%** |
| 1-10 minutes late, not flagged | 5,745 orders | **38.30% of all orders** |
| Dashboard chart measure | 1,420 / 12,997 | **10.93%** |

The dashboard's city and month charts use **1,420 delayed orders divided by 12,997 non-cancelled orders**, which mixes an all-order numerator with a non-cancelled denominator. That is why the charts show **10.93% overall** and **10.78% to 11.23% by city**, while the corrected non-cancelled rates are **9.49% overall** and **9.42% to 9.68% by city**.

The business should publish one definition. A reasonable choice is: **a delivered order is delayed when actual delivery time exceeds the estimate by 11 minutes or more**. Report the all-order rate and the non-cancelled rate separately, and label the 47.77% figure as an estimate-miss diagnostic, not a delay rate.

## 2. What actually moves delivery time

**Distance is the dominant pattern.** The 0-2 km group averages **46.40 minutes**, the 2-5 km group **51.95**, 5-10 km **62.76**, 10-15 km **74.54**, and above 15 km **112.95**. Distance explains about **74.6%** of the variation in delivery time. The eligible-order delay rate still rises from **6.03% to 9.76%**, but the effect is modest because the estimate already absorbs much of the distance effect.

**Preparation time matters, but it is not the main delay lever.** Its correlation with delivery time is **0.394**. Delay rates across preparation bands are **9.20%, 9.47%, 8.82%, 9.53% and 9.90%**, which is essentially flat. Preparation time is useful for duration monitoring, not for a blanket delay penalty.

**Traffic and weather are weak correlates.** Their correlations with delivery time are **0.163** and **0.136**. Chi-square tests against delay status give **p = 0.825** for traffic and **p = 0.174** for weather, but both tests use many sparse score categories and should be treated as rough checks. The score definitions are undocumented.

**The efficiency score is not an independent driver.** It has a **-0.819** correlation with delivery time and appears to be mechanically derived from duration. It should be presented as an outcome, not as a causal factor.

## 3. Where delay is not concentrated

| Segment | Eligible-order delay rate | Test |
| --- | --- | --- |
| City tier 1 | 9.42% | p = 0.462 across tiers |
| City tier 2 | 9.20% | |
| City tier 3 | 9.68% | |
| Premium | 10.03% | p = 0.294 |
| Non-premium | 9.28% | |
| Promo used | 9.44% | p = 0.637 |
| No promo | 9.54% | |
| Festival/weekend | 9.39% | p = 0.985 |
| Non-festival/weekday | 9.52% | |

Time patterns are visible but not statistically strong. Monthly eligible rates range from **8.50% to 10.65%** (p = 0.500). Hourly all-order rates range from **7.68% to 12.25%** (p = 0.343), with the highest rates at **22:00 (12.25%)**, **21:00 (11.20%)** and **13:00 (10.79%)**. Day codes range from **8.89% to 10.54%** (p = 0.137), but the weekday mapping is undocumented.

These are operational timing signals, not proven segment risks. A small peak-hour pilot is reasonable because it is cheap to test, not because the data proves a causal effect.

## 4. Refunds are the strongest customer-finance association

Delayed orders have a refund rate of **12.61% (179 of 1,420)**, compared with **3.23% (439 of 13,580)** for non-delayed orders. The odds ratio is about **4.32**. However, **439 of the 618 refunds (71%) are not linked to a flagged delay**, and the dataset has no refund amount or reason. The financial loss from refunds therefore cannot be calculated.

Cancellation is not associated with the delay flag: **13.10% for delayed orders** versus **13.38% for non-delayed orders** (p = 0.798). Customer ratings are also flat: **4.01 versus 3.99** (p = 0.632).

## 5. Dashboard, SQL and source reconciliation

- **Dashboard:** the KPI card shows **9.47%**, while the city and month charts use a different measure and show **10.93%**. The corrected non-cancelled rate is **9.49%**. City chart values of **10.78%, 10.46% and 11.23%** should be **9.42%, 9.20% and 9.68%**.
- **SQL:** the stored SQL results cover **11,099 rows**, not 15,000. Boolean flags were imported as text, so delay and refund percentages show 0.00. The SQL document is not reliable for totals or rates.
- **Excel:** the Excel PDF is a reconstructed record. Most counts match the CSV, but the hourly delayed sequence is explicitly unverified and the monthly table is partial.
- **Source README:** the original repository claims 1,925 cancelled and 1,077 delayed orders. The cleaned CSV shows **2,003 cancelled** and **1,420 delayed**. The CSV is the reliable source for this project.

## 6. Recommendations

1. **Fix the delay definition and dashboard measure before setting a target.** Use 9.47% for all orders and 9.49% for non-cancelled orders. Do not publish 10.93% as an eligible-order rate.
2. **Protect distance-aware ETA and dispatch.** Distance is the strongest duration driver, so route planning and realistic estimates matter more than segment-specific delay programmes.
3. **Build a refund triage process for flagged delayed orders.** Collect refund reasons and amounts so the financial impact can be measured.
4. **Run a small peak-hour capacity pilot at 22:00 and 13:00.** Measure delay rate, delivery time, cancellations and refunds before and after, with a comparison period.
5. **Do not create premium, promo, festival or city-tier delay programmes yet.** The differences are small and not statistically significant.
6. **Repair the SQL import and document the data dictionary.** Confirm the 11-minute threshold, the city and weekday mappings, and the traffic and weather score definitions.

## 7. Limitations

- This is an observational analysis. It shows associations, not causal effects.
- Refund amounts, refund reasons, delivery costs and currency are not in the dataset.
- Customer, partner and restaurant identifiers are missing, so partner-level accountability is not possible.
- City tier, traffic score, weather score and weekday definitions are undocumented.
- The data appears bounded and curated. Generalisation to a live platform requires validation.
- Mean imputation was used for 150 missing rating and tip values. The financial identity holds for the 14,850 non-missing rows, but the reported 99% match is partly an imputation artefact.

## Bottom line

The delay problem is real but smaller than the raw estimate-miss figure suggests. The most defensible headline is **9.47% of all orders and 9.49% of non-cancelled orders**, with **47.77%** reported separately as an estimate-miss diagnostic. Distance is the clearest operational lever, refunds are the strongest customer-finance association, and city, premium, promo and festival segments do not justify targeted delay programmes on this evidence.
