# 01. Business Understanding

## Project Title

**Food Delivery Analytics: Delivery Delays and Operational Performance**

## 1. Business Problem

The food delivery company is experiencing operational issues related to late deliveries. Customers are complaining about delayed orders, refunds are increasing, and restaurant partners are becoming dissatisfied.

These issues can negatively affect the company's overall business performance.

Late deliveries can reduce customer satisfaction, damage customer trust and loyalty, and discourage customers from placing future orders. Customers may also cancel orders or request refunds when deliveries take longer than expected.

Restaurant partners may also be affected because customers could associate a poor delivery experience with the restaurant itself. If these issues continue, restaurant partners may reconsider their association with the platform.

From the company's perspective, increasing refunds, cancellations and customer dissatisfaction can lead to financial losses and damage its reputation.

Potential contributing factors that require investigation include:

- Traffic conditions.
- Weather conditions.
- Delivery distance.
- Restaurant preparation efficiency.
- Delivery partner performance.
- Order characteristics.
- Time of day and day of the week.
- City tier and operational conditions.

These factors may be interconnected and could collectively influence delivery performance. However, they are currently hypotheses and must be investigated using the available data.

## 2. Business Impact and Stakeholders

The problem affects several interconnected stakeholders.

| Stakeholder | Potential impact |
|---|---|
| Customers | Late orders, dissatisfaction, reduced trust and loyalty, cancellations |
| Restaurant partners | Customer complaints, dissatisfaction and potential loss of business |
| Delivery partners | Operational pressure, longer delivery times and potentially inefficient order allocation |
| Company | Increasing refunds, cancellations, customer attrition and operational expenses |

The company needs to understand where delays occur, what operational conditions are associated with them and which improvements could improve delivery performance.

## 3. Business Objectives

The primary objectives of this investigation are:

1. Measure overall delivery performance and determine the proportion of orders delivered late versus on time.
2. Identify the city tiers experiencing the highest delivery delay rates.
3. Investigate time-related patterns, including peak hours, days of the week and weekends or festivals.
4. Evaluate restaurant preparation performance and investigate whether longer preparation times are associated with delivery delays.
5. Investigate whether traffic, weather, delivery distance and order characteristics are associated with longer delivery times.
6. Examine delivery partner characteristics and determine whether experience, ratings or delivery efficiency are associated with late deliveries.
7. Evaluate cancellations and refunds, distinguishing delay-related cases from other cases wherever the data permits.
8. Identify the operational factors most strongly associated with delivery delays.
9. Provide evidence-based recommendations that could help management improve delivery performance.

## 4. Analytical Questions

### A. Overall Delivery Performance

- What is the total number of orders?
- How many orders are delayed?
- What percentage of eligible delivered orders are delayed?
- What percentage of eligible delivered orders are delivered on time?
- What is the average actual delivery duration?
- How do delivery durations differ between delayed and non-delayed orders?

### B. Time Analysis

- Which hours experience the highest delivery delay rates?
- Which days of the week have higher delay rates?
- Are weekends and festival periods associated with increased delays?
- Are delays more frequent during lunch or dinner periods?
- Does order volume influence the observed number of delays?

### C. Location and Distance Analysis

- Which city tiers experience the highest delivery delay rates?
- Does delivery distance have an association with delivery duration?
- Are longer-distance orders more likely to be delayed?
- How do cancellation and refund rates vary across city tiers?

### D. Restaurant and Order Analysis

- Are longer restaurant preparation times associated with delivery delays?
- Is restaurant rating associated with delivery performance?
- Is the number of items ordered associated with longer delivery or preparation times?
- Are there order characteristics associated with increased delays?

### E. Delivery Partner Analysis

- Is delivery partner experience associated with delivery duration?
- Is delivery partner rating associated with delivery performance?
- Is delivery efficiency associated with late deliveries?
- Are longer delivery durations associated with lower efficiency scores?

### F. Operational Conditions

- How are traffic conditions associated with delivery duration?
- How are weather conditions associated with delivery duration?
- Do traffic and weather conditions together show a stronger association with delays?
- Which available operational variables show the strongest relationship with delayed deliveries?

### G. Financial and Order Outcome Analysis

- How many orders are cancelled?
- How many orders are refunded?
- How many refunded orders are also flagged as delayed?
- How do cancellations and refunds vary across operational conditions?
- What is the financial impact of refunds, if actual refund amounts are available?
- Can delivery cost increases be quantified using the available data?

## 5. KPIs and Definitions

The following KPIs will be considered during the investigation.

| KPI | Proposed definition | Required information |
|---|---|---|
| Total orders | Number of unique orders | Order ID |
| Delayed orders | Number of eligible orders flagged as delayed | Delay flag and order eligibility |
| Delay rate | Delayed eligible orders / eligible delivered orders × 100 | Delay flag and order status |
| On-time rate | On-time eligible orders / eligible delivered orders × 100 | Delay flag and order status |
| Average delivery time | Average actual delivery duration | Delivery time |
| Average estimated delivery time | Average estimated delivery duration | Estimated delivery time |
| Average delivery distance | Average delivery distance | Delivery distance |
| Cancellation rate | Cancelled orders / total orders × 100 | Cancellation flag |
| Refund rate | Refunded orders / relevant orders × 100 | Refund flag and relevant denominator |
| Average preparation time | Average restaurant preparation duration | Preparation time |
| Average delivery efficiency score | Average recorded delivery efficiency score | Delivery efficiency score |

**Important KPI consideration:** The final delay-rate denominator must be established after validating order eligibility, cancellation status and the meaning of the delayed-delivery flag. The initial calculation using all records is only a preliminary proportion.

## 6. Data Requirements

The investigation requires data related to:

- Order identifiers and order timing.
- Customer and order characteristics.
- City tier and delivery distance.
- Restaurant preparation duration and rating.
- Actual and estimated delivery durations.
- Traffic and weather conditions.
- Delivery partner experience, rating and efficiency.
- Order value and payment-related amounts.
- Cancellation, delay and refund indicators.

The selected dataset contains many of these fields. However, some client questions may not be answerable because certain identifiers and financial details are unavailable.

## 7. Scope of the Investigation

### Included in scope

- Overall delivery performance.
- Delay patterns across available time variables.
- City-tier comparisons.
- Delivery distance analysis.
- Restaurant preparation-time analysis.
- Traffic and weather analysis.
- Delivery partner characteristic analysis.
- Cancellation and refund patterns.
- Statistical investigation of relationships between available variables.
- Management dashboard and operational recommendations.

### Outside the current dataset's scope

The following questions cannot be answered directly without additional data:

- Which individual restaurants repeatedly delay orders.
- Which individual delivery partners repeatedly cause delays.
- Which specific neighbourhoods or delivery zones experience the most delays.
- Which food categories cause longer preparation times.
- The exact monetary value of refunds attributable to delays.
- The actual increase in delivery operating costs.
- The exact reason for every cancellation or refund.

These limitations will be communicated in the final report rather than replaced with assumptions.

## 8. Tools and Approach

| Tool | Planned use |
|---|---|
| Microsoft Excel | Initial data exploration, PivotTables and basic validation |
| Python | Data quality assessment, cleaning, exploratory analysis and statistical testing |
| SQL | Structured querying, KPI calculation and business analysis |
| Power BI | Interactive management dashboard |
| GitHub | Project version control and documentation |

## 9. Expected Deliverables

1. Business understanding and requirements document.
2. Dataset discovery and data quality assessment.
3. Cleaned and validated dataset.
4. Python data cleaning and exploratory analysis notebook.
5. SQL scripts and query results.
6. Statistical analysis and interpretation.
7. Power BI management dashboard.
8. Final findings and recommendations report.
9. GitHub project repository and resume-ready project summary.

## 10. Expected Business Value

The investigation aims to help management:

- Understand the scale of delivery delays.
- Identify when and where delays are more common.
- Understand which operational conditions are associated with longer delivery times.
- Monitor cancellations and refunds.
- Prioritise operational improvements based on evidence.
- Identify data gaps that should be addressed in future reporting.

The final recommendations will be based on validated findings. Correlation or statistical association will not be presented as proof of causation.