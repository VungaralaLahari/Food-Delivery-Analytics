# 02. Dataset Discovery and Initial Exploration

## Project

**Food Delivery Analytics: Delivery Delays and Operational Performance**

## 1. Dataset Overview

The selected dataset contains 15,000 records and 30 columns related to food delivery operations.

It includes information about orders, customers, delivery distances, restaurant preparation times, traffic conditions, weather conditions, delivery partner characteristics, financial values, cancellations and refunds.

### Dataset Information

| Attribute | Details |
|---|---|
| Dataset name | food_delivery_analytics_dataset.csv |
| Dataset source | GitHub repository by Hemanth7l |
| Repository | https://github.com/Hemanth7l/Food-Delivery-Analytics |
| Dataset file | https://github.com/Hemanth7l/Food-Delivery-Analytics/blob/main/Dataset/food_delivery_analytics_dataset.csv |
| Total records | 15,000 |
| Total columns | 30 |
| Record granularity | Expected to represent one order per row; uniqueness checked during initial validation |
| File format | CSV |
| Initial exploration tool | Microsoft Excel |
| Dataset licence | Not identified from the repository information inspected; requires confirmation |

The dataset was selected because it contains several operational variables that can be used to investigate delivery performance and potential factors associated with late deliveries.

## 2. Available Data Categories

The dataset contains the following columns:

### Order Information

- order_id
- order_hour
- order_day_of_week
- order_month

### Customer Information

- customer_age
- customer_loyalty_score
- customer_rating
- premium_customer_flag

### Location and Delivery Distance

- city_tier
- delivery_distance_km

### Restaurant Information

- preparation_time_minutes
- restaurant_rating

### Delivery Information

- delivery_time_minutes
- estimated_delivery_time

### Operational Conditions

- traffic_level_score
- weather_severity_score
- festival_or_weekend_flag

### Delivery Partner Information

- delivery_partner_rating
- delivery_partner_experience_years
- delivery_efficiency_score

### Financial Information

- order_value
- delivery_fee
- discount_amount
- tip_amount
- final_amount_paid

### Order Characteristics

- number_of_items
- promo_code_used

### Business Outcome Indicators

- cancellation_flag
- delayed_delivery_flag
- refund_flag

## 3. Initial Exploration Using Microsoft Excel

Microsoft Excel was used for the initial exploration of the dataset.

PivotTables were created to understand order distribution, delivery performance and the distribution of operational variables.

The initial exploration included:

1. Total order volume.
2. Delayed, cancelled and refunded orders.
3. Delivery performance across city tiers.
4. Hourly order and delay distribution.
5. Weekly order and delay distribution.
6. Monthly order distribution.
7. Delivery distance and delayed-order counts.
8. Restaurant preparation time and order outcomes.
9. Traffic and weather conditions.
10. Customer age and order characteristics.
11. Delivery partner characteristics.
12. Customer and operational ratings.

The purpose of this exploration was to understand the structure of the data, identify potentially useful variables and develop areas for deeper investigation.

## 4. Initial Excel Findings

The following figures are preliminary PivotTable observations from the downloaded dataset. They are not yet final validated business KPIs.

### 4.1 Overall Dataset Observations

| Metric | Preliminary result |
|---|---:|
| Total records / order IDs counted | 15,000 |
| Delayed orders | 1,420 |
| Cancelled orders | 2,003 |
| Refunded orders | 618 |
| Delayed and refunded orders | 179 |
| Average customer rating | 3.99 |

The preliminary delayed-order proportion is:

1,420 / 15,000 × 100 = 9.47%

This figure represents the proportion of all records flagged as delayed, based on the initial PivotTable.

It must not yet be treated as the final delivery delay rate because the eligible delivered-order population and flag definitions must be validated.

Cancellation and refund figures also require validation of their flag values and appropriate denominators.

### 4.2 City-Tier Analysis

The initial PivotTable compared total orders and delayed orders across city tiers.

| City tier | Total orders | Delayed orders | Preliminary delay rate |
|---|---:|---:|---:|
| Tier 1 | 3,723 | 347 | 9.32% |
| Tier 2 | 3,757 | 340 | 9.05% |
| Tier 3 | 7,520 | 733 | 9.75% |
| Total | 15,000 | 1,420 | 9.47% |

**Initial observation:**

Tier 3 has the highest number of delayed orders. However, it also has the highest order volume.

The preliminary delay rates across the three city tiers are relatively similar. Further investigation is required before concluding that one city tier performs significantly worse than another.

### 4.3 Time Analysis

Hourly PivotTables were created to examine:

- Total orders by hour.
- Delayed orders by hour.
- Cancelled orders by hour.

The purpose was to identify possible periods of higher delivery demand and increased delays.

However, raw delayed-order counts alone cannot identify the worst-performing hours. Delay rates should be calculated using the relevant order denominator for each hour.

The initial hourly PivotTable results will be revalidated during the deeper analysis before any specific hour is identified as a high-risk period.

### 4.4 Day-of-Week Analysis

The `order_day_of_week` field was examined using a PivotTable.

**Observation:** Only six distinct weekday values are present in the supplied dataset.

This is an important data limitation.

The available information does not establish why the seventh weekday is absent. The analysis will therefore:

- Preserve the original weekday values.
- Record the six observed categories.
- Avoid inventing or assuming the missing weekday.
- Investigate the effect of the incomplete weekday coverage on weekly comparisons.
- Disclose this limitation in the final report.

Weekly comparisons should be interpreted carefully because the dataset does not currently represent all seven weekday categories.

### 4.5 Monthly Analysis

Monthly order distribution was explored using PivotTables.

The purpose was to understand whether order volumes vary across the available months.

Further analysis will investigate whether monthly differences in order volume are accompanied by changes in delay rates.

The dataset contains an order-month field but does not provide a complete timestamp or a confirmed year for each order. Therefore, the analysis cannot establish long-term year-over-year trends.

### 4.6 Delivery Distance Analysis

The initial PivotTable grouped delivery distances into approximate intervals and counted delayed orders.

| Delivery distance interval | Delayed orders |
|---|---:|
| 0–10 km | 329 |
| 10–20 km | 350 |
| 20–30 km | 360 |
| 30–40 km | 381 |
| Total | 1,420 |

**Initial observation:**

The delayed-order count increases across the distance intervals in the supplied PivotTable.

However, these figures do not show the total number of orders in each distance interval.

Therefore, it is not yet possible to conclude that longer-distance orders have a higher probability of being delayed.

The next analysis will compare delay rates across distance bands and investigate the relationship between distance and actual delivery duration.

### 4.7 Restaurant Preparation-Time Analysis

Preparation-time intervals were explored against cancellation and delay counts.

The purpose was to investigate whether longer restaurant preparation times are associated with poorer delivery performance.

Preparation time will also be compared directly with actual delivery duration and delayed-delivery outcomes during the deeper analysis.

**Limitation:** The dataset does not contain restaurant identifiers or restaurant names. Individual restaurant performance and recurring restaurant-level delays cannot be measured.

### 4.8 Traffic and Weather Analysis

Traffic and weather scores were explored against delayed-order counts and other order outcomes.

These variables may help explain differences in delivery performance under different operating conditions.

However, raw delayed-order counts do not account for the number of orders exposed to each traffic or weather condition.

Further investigation will use appropriate rates and comparisons, after the meaning and scale of the scores have been verified.

### 4.9 Customer and Order Characteristics

Additional PivotTables explored:

- Customer age distribution.
- Customer age against order value.
- Customer age against cancellations.
- Customer age against refunds.
- Number of orders and order characteristics.

These analyses provide an initial understanding of the customer and order profile.

They are supporting exploratory analyses rather than confirmed explanations for delivery delays.

## 5. Dataset Suitability Assessment

The dataset provides a useful starting point for investigating food delivery operational performance.

However, not all original client requirements can be answered completely.

| Client requirement | Suitability | Limitation |
|---|---|---|
| Overall delivery performance | Partial to good | Delivered-order eligibility and flag definitions require validation |
| Time analysis | Partial | No complete timestamp and only six weekday values |
| City-tier analysis | Available | No specific city, neighbourhood or delivery zone |
| Restaurant analysis | Partial | Preparation time and rating available, but no restaurant identifier |
| Delivery partner analysis | Partial | Experience, rating and efficiency available, but no individual partner identifier |
| Food item analysis | Limited | Number of items available, but no food names or categories |
| Traffic analysis | Available after validation | Score meaning and scale require confirmation |
| Weather analysis | Available after validation | Score meaning and scale require confirmation |
| Refund analysis | Partial | Refund flag available, but no actual refund amount or reason |
| Financial impact | Partial | Order-related financial fields exist, but actual refund and delivery cost amounts are not identified |
| Root-cause investigation | Partial | Several potentially relevant variables are available, but observational data cannot establish causation on its own |

## 6. Data Limitations Identified

The following limitations have been identified during dataset discovery and initial exploration.

### 6.1 Missing Restaurant Identifiers

The dataset contains restaurant preparation time and restaurant rating, but no restaurant ID or restaurant name.

Consequently, individual restaurant performance cannot be compared, and recurring delays from specific restaurants cannot be identified.

### 6.2 Missing Delivery Partner Identifiers

Delivery partner experience, rating and efficiency are available.

However, there is no individual delivery partner identifier.

The analysis can investigate relationships involving partner characteristics, but cannot identify individual partners with repeated delays.

### 6.3 Limited Location Information

The dataset contains city tiers and delivery distance.

It does not contain specific cities, neighbourhoods, delivery zones or geographic coordinates.

Consequently, detailed location-based delay mapping is not possible.

### 6.4 Missing Food Categories

The dataset contains the number of items in an order but does not identify individual food items or food categories.

The number of items can be investigated as an order-size variable, but food-category preparation analysis is not possible.

### 6.5 Missing Refund Amounts and Reasons

A refund flag is available, but the dataset does not identify actual refund amounts or refund reasons.

The analysis can count refunded orders and investigate their relationship with delay indicators.

It cannot reliably calculate the monetary value of refunds attributable to delivery delays.

### 6.6 Missing Delivery Cost Information

The dataset does not provide a clearly identified delivery operating cost per order.

Therefore, the actual increase in delivery costs cannot be quantified using the available information.

### 6.7 Incomplete Weekday Coverage

Only six distinct values are present in `order_day_of_week`.

The missing weekday and the reason for its absence have not been established.

Weekly analysis must account for this limitation.

### 6.8 Missing Complete Timestamps

The dataset contains order hour, day and month fields, but not a complete order and delivery timestamp.

This limits detailed chronological analysis and the ability to calculate exact elapsed time from timestamp fields.

## 7. Dataset Source and Version Validation

The dataset was obtained from the following public GitHub repository:

https://github.com/Hemanth7l/Food-Delivery-Analytics

The selected CSV file is:

`Dataset/food_delivery_analytics_dataset.csv`

The repository README also provides a project overview and summary metrics.

An important discrepancy was observed during source comparison:

| Metric | Initial Excel exploration | Repository README summary |
|---|---:|---:|
| Total records | 15,000 | 15,000 |
| Delayed orders | 1,420 | 1,077 |
| Cancelled orders | 2,003 | 1,925 |
| Refunded orders | 618 | 618 |

These figures do not fully match.

Possible explanations include different dataset versions, different filtering rules, different flag definitions or different order eligibility criteria.

The discrepancy must be investigated using the exact downloaded CSV and the definitions applied in the repository's analysis.

The Excel figures will not automatically be replaced with the README figures. The dataset used for this project will be validated independently.

The dataset licence was not identified from the repository information inspected. Its licence status should be confirmed before redistribution or publication of the data.

## 8. Initial Data Validation Checks Completed in Excel

The following initial checks were completed during dataset discovery:

1. Dataset source identified.
2. Dataset dimensions recorded.
3. Order ID uniqueness inspected.
4. Distinct values in the cancellation, delay and refund flags inspected.
5. Delivery-time and estimated-delivery-time definitions investigated.
6. Traffic and weather score definitions investigated.
7. Distinct weekday values inspected.
8. Initial PivotTable exploration completed.

The weekday field contains six distinct values. This has been recorded as a limitation.

Any field definitions that are not explicitly documented by the dataset source will remain unverified rather than being assumed.

Detailed missing-value profiling, duplicate-row detection, data-type checks, invalid-value checks and cleaning will be performed systematically in Python.

## 9. Tools and Methodology

The project will use the following workflow:

| Tool | Responsibility |
|---|---|
| Excel | Initial exploration, PivotTables and basic validation |
| Python | Systematic data quality assessment, cleaning, EDA and statistical analysis |
| SQL | Structured business analysis, KPI calculations and query reporting |
| Power BI | Interactive dashboard and management reporting |

Excel was used to develop an initial understanding of the dataset.

Python will be used to conduct systematic data profiling and prepare a validated analytical dataset.

SQL will be used to investigate the business questions using structured queries and documented query results.

Power BI will be used to communicate the final findings through an interactive management dashboard.

## 10. Next Steps

The next stage is data quality assessment and preparation using Python.

Planned activities include:

1. Load the downloaded CSV and inspect its structure.
2. Validate the number of rows and columns.
3. Inspect data types.
4. Check missing values and missing-value percentages.
5. Identify duplicate rows and duplicate order IDs.
6. Validate numerical ranges and categorical values.
7. Investigate outliers and unusual observations.
8. Validate the three business outcome flags.
9. Investigate the six-category weekday field.
10. Review the delivery-time and estimated-delivery-time definitions.
11. Document all quality issues and decide how each should be handled.
12. Export a cleaned dataset while preserving the original input file.

After data preparation, the cleaned dataset will be used for SQL business analysis and deeper Python exploratory and statistical analysis.

## 11. Preliminary Conclusion

The selected dataset contains 15,000 records and 30 columns with useful information about food delivery orders, customers, delivery operations, operational conditions and order outcomes.

Initial Excel exploration identified 1,420 records flagged as delayed, 2,003 cancelled records and 618 refunded records. These are preliminary counts that require validation.

The initial exploration also identified differences in delayed-order counts across city tiers and delivery-distance intervals.

Traffic, weather, preparation time and delivery partner characteristics provide opportunities for further investigation.

However, the dataset has important limitations, including the absence of restaurant and delivery partner identifiers, specific geographic locations, refund amounts, delivery costs and one weekday category.

T

