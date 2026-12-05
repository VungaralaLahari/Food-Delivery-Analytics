import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from docx_helpers import *
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHOT = os.path.join(ROOT, "Screenshots")

doc = setup_document(
    "Business Insights and Client Recommendations",
    "Food Delivery Analytics: Delivery Delays and Operational Performance",
    "Food Delivery Analytics | Business Insights and Client Recommendations"
)

cover(
    doc,
    "Business Insights and\nClient Recommendations",
    "Food Delivery Analytics: Delivery Delays and Operational Performance",
    "What the data supports, what it does not, and what operations should do next",
    [
        "Prepared for: Food delivery operations, customer experience and finance leadership",
        "Prepared by: Data Analyst Portfolio Project",
        "Dataset: 15,000 cleaned food delivery orders",
        "Version: 1.0 | December 2026",
        "Status: Portfolio project, not a live client engagement",
    ]
)

# Document control
doc.add_heading("Document Control", level=1)
add_table(doc,
    ["Item", "Detail"],
    [
        ["Report title", "Business Insights and Client Recommendations"],
        ["Project", "Food Delivery Analytics: Delivery Delays and Operational Performance"],
        ["Version", "1.0"],
        ["Date", "December 2026"],
        ["Prepared by", "Data Analyst Portfolio Project"],
        ["Primary data source", "Data/cleaned_food_delivery_analytics_dataset.csv"],
        ["Raw data source", "Data/food_delivery_analytics_dataset.csv"],
        ["Dashboard", "PowerBI/Food_Delivery_Analytics.pbix"],
        ["Companion guide", "Complete learning guide (separate PDF)"],
        ["Scope", "Descriptive and diagnostic analysis of 15,000 food delivery orders"],
        ["Out of scope", "Causal experimentation, live forecasting, refund-loss accounting, partner-level accountability"],
    ],
    widths=[1.6, 5.0], font_size=9)

add_callout(doc, "How to read this report",
    "Section A is the executive summary. Section B walks through every dashboard page and visual. "
    "Section C explains the major insights. Section D converts the evidence into business decisions. "
    "Section E gives prioritised recommendations. Section F explains business value and how to measure it. "
    "Section G records limitations and verification needs. Section H is a short client-ready narrative. "
    "The appendix contains definitions and a full reconciliation of Python, Excel, SQL and Power BI.")

# Contents
doc.add_heading("Contents", level=1)
add_toc(doc)
add_para(doc, "If the contents list does not populate automatically, right-click it and choose Update Field.", italic=True, size=9, color=GREY)

# Section A
doc.add_heading("A. Executive Summary", level=1)
add_para(doc, "The platform's delay problem is real but smaller than the raw actual-versus-estimate comparison suggests. The supplied delay flag marks 1,420 of 15,000 orders, or 9.47%. If cancelled orders are removed from the denominator, the rate is 1,234 of 12,997, or 9.49%. Both calculations point to the same headline: roughly one in ten orders is flagged as late.")
add_para(doc, "The bigger measurement issue is that 7,165 orders, or 47.77%, took longer than the estimate by any amount. Of those, 5,745 were only 1 to 10 minutes late and were not flagged. The supplied flag behaves like an 11-minute threshold. That is a defensible service tolerance, but it must be stated explicitly. Without that definition, two teams can look at the same data and report 9.5% and 47.8% as the delay rate.")
add_callout(doc, "Executive bottom line",
    "Use 9.47% as the all-order delay rate and 9.49% as the non-cancelled delay rate. Treat 47.77% as a separate estimate-miss diagnostic. Do not mix the two. "
    "The strongest operational correlate of delivery time is distance, not traffic, weather or preparation time. "
    "The strongest customer-finance association is between the supplied delay flag and refunds: 12.61% versus 3.23%. "
    "However, 71% of refunds are not linked to a flagged delay, and refund amounts are missing, so the financial loss cannot be calculated.")

add_para(doc, "Five findings stand out.", bold=True)
add_bullets(doc, [
    "**Delay is concentrated in duration, not in a single city or customer segment.** City tier, festival periods, premium status and promo use are not statistically significant. Month, hour and day-code differences are also not significant at conventional levels.",
    "**Distance is the clearest operational pattern.** Average delivery time rises from 46.40 minutes for 0-2 km to 112.95 minutes for above 15 km. The correlation with delivery time is 0.864. The reported delay rate rises only modestly because the estimate already absorbs much of the distance effect.",
    "**Traffic and weather are weak correlates.** Their correlations with delivery time are 0.163 and 0.136. Chi-square tests against delay status produce p-values of 0.825 for traffic and 0.174 for weather, but both tests use many sparse score categories and should be read only as rough checks. The score definitions are undocumented.",
    "**Refunds are strongly associated with the supplied delay flag.** The refund rate is 12.61% for flagged orders and 3.23% for unflagged orders, with an odds ratio of about 4.32. This is an association, not proof of causation, and most refunds sit outside the flagged group.",
    "**The dashboard and SQL outputs need reconciliation.** The dashboard uses a chart measure that divides all delayed orders by non-cancelled orders, producing 10.93% overall and 10.78% to 11.23% by city tier. The SQL results document is based on an 11,099-row import with text-typed booleans. Neither should be used for final performance management until corrected.",
])

add_para(doc, "The recommended sequence is deliberately practical.", bold=True)
add_numbers = [
    "Fix the delay definition and the Power BI measure before publishing any performance target.",
    "Protect the distance-aware ETA and dispatch process, because distance is the dominant driver of duration.",
    "Build a refund triage process for flagged delayed orders, while collecting refund reasons and amounts.",
    "Run a small peak-hour capacity pilot around 22:00 and 13:00, where observed delay rates are highest, and evaluate it properly.",
    "Collect restaurant IDs, partner IDs, refund amounts, refund reasons and delivery costs so that the next phase can quantify financial impact.",
]
for item in add_numbers:
    p = doc.add_paragraph(style="List Number")
    add_inline(p, item)

# Section B
doc.add_heading("B. Dashboard-by-Dashboard Analysis", level=1)
add_para(doc, "This section reviews all three Power BI pages. For each page, it explains what the page is for, what the visuals show, what the actual values are, what the pattern means, whether the pattern is statistically meaningful, and what decision follows. The report distinguishes the dashboard's displayed values from corrected values where the measure definition is inconsistent.")

# B1
doc.add_heading("B1. Delivery Performance", level=2)
add_image(doc, os.path.join(SHOT, "Delivery_Performance_Overview.jpg"), 6.3,
          "Figure 1. Delivery Performance page. Source: Screenshots/Delivery_Performance_Overview.jpg")

add_para(doc, "**Purpose.** This is the executive page. It answers five questions: how many orders are in the dataset, how often orders are delayed, how often they are cancelled, how often they are refunded, and how long delivery takes. It then shows monthly delay trend, hourly delay trend, city-tier comparison and order-status mix.")

add_heading = doc.add_heading("B1.1 KPI cards", level=3)
add_table(doc,
    ["KPI card", "Displayed value", "Correct calculation", "What it means", "Caution"],
    [
        ["Total Orders", "15K", "15,000 unique orders", "Dataset volume", "One row per order; no customer ID"],
        ["Delay Rate", "0.09", "1,420 / 15,000 = 9.47%", "Share of all orders flagged delayed", "Formatted as a decimal, not 9.47"],
        ["Cancellation Rate", "13.35", "2,003 / 15,000 = 13.35%", "Share of all orders cancelled", "Cancellation reason is missing"],
        ["Refund Rate", "4.12", "618 / 15,000 = 4.12%", "Share of all orders refunded", "Refund amount and reason are missing"],
        ["Average Delivery Time", "94.14", "Mean of delivery_time_minutes", "Average actual duration in minutes", "Includes cancelled orders"],
    ],
    widths=[1.25, 1.05, 1.55, 1.55, 1.25], font_size=8.2)

add_para(doc, "**Observation.** The five cards are internally consistent. Total orders, cancellation rate, refund rate and average delivery time all match the cleaned dataset. The delay card is also correct, but its formatting is easy to misread: 0.09 is 9.47%, not 9 percentage points.")
add_para(doc, "**Implication.** A management audience needs one number with one denominator. The card should show 9.47% and state that it is based on all orders. If operations is accountable only for non-cancelled orders, show 9.49% on a second card or in a tooltip.")
add_para(doc, "**Decision.** Standardise the headline KPI before using it in a target, bonus or operating review. The difference between 9.47% and 9.49% is trivial, but the difference between 9.47% and 10.93% is not.")

doc.add_heading("B1.2 Delivery Delay Trend by Month", level=3)
add_para(doc, "**What the visual shows.** A line chart of `Delay Percentage` by `order_month`. The measure divides distinct delayed orders by distinct non-cancelled orders. Because delayed orders include some cancelled orders, the numerator and denominator cover different populations.")
add_table(doc,
    ["Month", "Dashboard value", "All-order rate", "Corrected non-cancelled rate", "Gap"],
    [
        ["Jan", "10.60%", "9.08%", "8.79%", "+1.81 pp"],
        ["Feb", "9.78%", "8.43%", "8.95%", "+0.83 pp"],
        ["Mar", "10.97%", "9.45%", "10.05%", "+0.92 pp"],
        ["Apr", "10.86%", "9.42%", "9.71%", "+1.15 pp"],
        ["May", "11.94%", "10.39%", "10.65%", "+1.29 pp"],
        ["Jun", "10.46%", "9.19%", "8.80%", "+1.66 pp"],
        ["Jul", "9.78%", "8.45%", "8.50%", "+1.28 pp"],
        ["Aug", "12.55%", "10.73%", "10.47%", "+2.08 pp"],
        ["Sep", "11.10%", "9.64%", "10.00%", "+1.10 pp"],
        ["Oct", "11.27%", "9.86%", "9.79%", "+1.48 pp"],
        ["Nov", "11.98%", "10.52%", "9.60%", "+2.38 pp"],
        ["Dec", "9.83%", "8.47%", "8.63%", "+1.20 pp"],
    ],
    widths=[0.65, 1.15, 1.15, 1.65, 0.85], font_size=8.0, align_center=True)
add_para(doc, "**Observation.** The dashboard line moves between 9.78% and 12.55%. The corrected non-cancelled rate moves between 8.50% and 10.65%. The all-order rate moves between 8.43% and 10.73%. The shape is similar, but the dashboard values are inflated by roughly 1 to 2.4 percentage points.")
add_para(doc, "**Is it significant?** No. A chi-square test across the 12 months gives p = 0.500. The monthly differences are consistent with normal variation.")
add_para(doc, "**Business meaning.** There is no evidence of a sustained seasonal crisis. August and November look worse on the dashboard, but the corrected rates are 10.47% and 9.60%, and the test is not significant. Treat these as monitoring signals, not proof of a seasonal effect.")
add_para(doc, "**Decision.** Do not launch a seasonal campaign based on this chart. Fix the measure, then monitor a rolling 3-month rate with control limits.")

doc.add_heading("B1.3 Hourly Delivery Delay Trend", level=3)
add_para(doc, "**What the visual shows.** A line chart of `Delay_rate` by `order_hour`. This measure is delayed orders divided by all orders, so it is consistent with the KPI card. The chart also includes a tooltip for order count and delay rate.")
add_table(doc,
    ["Hour group", "Observed pattern", "Highest / lowest", "Business reading"],
    [
        ["Late night (22:00-23:00)", "22:00 = 12.25%; 23:00 = 8.96%", "22:00 is the highest hour", "Possible late-evening capacity pinch"],
        ["Lunch (12:00-14:00)", "12:00 = 10.80%; 13:00 = 10.79%; 14:00 = 9.30%", "Above baseline", "Lunch peak is visible but modest"],
        ["Afternoon (15:00-17:00)", "10.10%, 8.53%, 10.45%", "Mixed", "No stable afternoon pattern"],
        ["Morning (08:00-10:00)", "7.91%, 7.68%, 9.13%", "09:00 is the lowest hour", "Morning is comparatively stable"],
        ["Overall test", "Chi-square across 24 hours: p = 0.343", "Not significant", "Treat as a monitoring signal"],
    ],
    widths=[1.55, 2.15, 1.35, 1.65], font_size=8.2)
add_para(doc, "**Observation.** The highest observed rate is at 22:00, followed by 13:00 and 21:00. The lowest is at 09:00. The differences are not statistically significant across all 24 hours.")
add_para(doc, "**Business meaning.** A peak-hour pilot is still reasonable because the cost of a small pilot is low and the operational hypothesis is plausible. It should not be presented as a proven effect. The pilot should measure delay rate, delivery time, cancellation and refund rate before and after, with a comparison period.")
add_para(doc, "**Decision.** Run a limited staffing or dispatch pilot at 22:00 and 13:00. Do not reallocate large budgets until the pilot shows a repeatable improvement.")

doc.add_heading("B1.4 Delay Rate Across City Tiers", level=3)
add_para(doc, "**What the visual shows.** A clustered column chart of `Delay Percentage` by `city_tier`. The displayed values are 10.78%, 10.46% and 11.23%. These match all delayed orders divided by non-cancelled orders, not the corrected eligible-order rate.")
add_table(doc,
    ["City tier", "Orders", "Cancelled", "Delayed (all)", "Dashboard value", "Corrected non-cancelled rate", "All-order rate"],
    [
        ["1", "3,723", "505", "347", "10.78%", "9.42%", "9.32%"],
        ["2", "3,757", "506", "340", "10.46%", "9.20%", "9.05%"],
        ["3", "7,520", "992", "733", "11.23%", "9.68%", "9.75%"],
    ],
    widths=[0.7, 0.8, 0.8, 0.9, 1.15, 1.55, 0.9], font_size=8.0, align_center=True)
add_para(doc, "**Observation.** The dashboard suggests Tier 3 has the highest delay rate at 11.23%. The corrected rates are 9.42%, 9.20% and 9.68%, and the all-order rates are 9.32%, 9.05% and 9.75%. The ranking is not stable across definitions, and the differences are small.")
add_para(doc, "**Is it significant?** No. Chi-square p = 0.462.")
add_para(doc, "**Business meaning.** City tier is not a useful segmentation for delay intervention in this dataset. Tier 3 has more orders, so it contributes more absolute delayed orders, but its rate is not materially different.")
add_para(doc, "**Decision.** Do not create a city-tier-specific delay programme. Use city tier only for volume and capacity planning, and add real city or zone identifiers before making location claims.")

doc.add_heading("B1.5 Order Status Overview", level=3)
add_para(doc, "**What the visual shows.** A donut chart of the calculated column `Order Status Category`. The category is mutually exclusive because it uses a SWITCH with priority: Cancelled first, then Delayed, then Refunded, then Remaining.")
add_table(doc,
    ["Category", "Orders", "Share", "Definition"],
    [
        ["Remaining Orders", "11,380", "75.87%", "Not cancelled, not delayed, not refunded"],
        ["Cancelled", "2,003", "13.35%", "Cancellation flag is true"],
        ["Delayed", "1,234", "8.23%", "Not cancelled, delayed flag is true"],
        ["Refunded", "383", "2.55%", "Not cancelled, not delayed, refund flag is true"],
        ["Total", "15,000", "100.00%", "Mutually exclusive categories"],
    ],
    widths=[1.45, 0.9, 0.85, 3.35], font_size=8.2, align_center=False)
add_para(doc, "**Observation.** The donut sums to 15,000, which is good. The delayed slice is 1,234, not 1,420, because 186 delayed orders were also cancelled and are counted in the cancelled slice. The refunded slice is 383, not 618, because 179 delayed-refunded and 78 cancelled-refunded orders are counted elsewhere.")
add_para(doc, "**Business meaning.** The donut is a status mix, not a delay or refund rate. It is useful for executive orientation, but it cannot be used to read the delay rate or refund rate. The KPI cards must carry those numbers.")
add_para(doc, "**Decision.** Keep the donut, but add a subtitle: 'Mutually exclusive status, priority order: cancelled, delayed, refunded, remaining.' This prevents misreading.")

# B2
doc.add_heading("B2. Operational Performance", level=2)
add_image(doc, os.path.join(SHOT, "Operational_Performance_Analysis.jpg"), 6.3,
          "Figure 2. Operational Performance page. Source: Screenshots/Operational_Performance_Analysis.jpg")
add_para(doc, "**Purpose.** This page tests the operational hypotheses: does distance, preparation time, traffic, weather, partner experience or delivery efficiency explain delivery time and reported delay?")

doc.add_heading("B2.1 KPI cards", level=3)
add_table(doc,
    ["KPI card", "Value", "Calculation", "Interpretation"],
    [
        ["Average Delivery Time", "94.14", "Mean of delivery_time_minutes", "Long delivery duration overall"],
        ["Average Distance", "20.13 km", "Mean of delivery_distance_km", "Long-distance mix"],
        ["Average Efficiency Score", "59.17", "Mean of delivery_efficiency_score", "Score definition undocumented"],
        ["Average Preparation Time", "32.75", "Mean of preparation_time_minutes", "About half an hour in the kitchen"],
    ],
    widths=[1.55, 0.9, 2.0, 2.25], font_size=8.2)
add_para(doc, "**Observation.** The average delivery is 94.14 minutes and the average distance is 20.13 km. These are long for a food delivery context, which suggests either a wide service area or a dataset that is not a typical dense-city operation. The preparation time is 32.75 minutes.")
add_para(doc, "**Caution.** The efficiency score is strongly negatively correlated with delivery time (r = -0.819). Its definition is not documented. It may be derived from delivery time, in which case using it as an explanatory variable is circular. Treat it as a performance score, not a cause.")

doc.add_heading("B2.2 Average Delivery Time by Distance Range", level=3)
add_table(doc,
    ["Distance range", "Orders", "Average delivery time", "Corrected delay rate", "Reading"],
    [
        ["0-2 km", "662", "46.40 min", "6.03%", "Short trips are much faster"],
        ["2-5 km", "1,203", "51.95 min", "8.88%", "Sharp step up"],
        ["5-10 km", "1,832", "62.76 min", "9.50%", "Gradual increase"],
        ["10-15 km", "1,895", "74.54 min", "9.74%", "Plateau begins"],
        ["Above 15 km", "9,408", "112.95 min", "9.76%", "Dominant volume and duration"],
    ],
    widths=[1.15, 0.75, 1.35, 1.35, 2.1], font_size=8.2, align_center=True)
add_para(doc, "**Observation.** Distance is the strongest correlate of delivery time. Pearson r = 0.864, Spearman rho = 0.871, and a simple linear model explains about 74.6% of the variance. The average time more than doubles from the shortest to the longest band.")
add_para(doc, "**Important nuance.** The reported delay rate is fairly flat, rising from 6.03% to 9.76%. Long distances make deliveries longer, but the estimate already accounts for much of that. Distance is therefore a duration and planning problem more than a delay-flag problem.")
add_para(doc, "**Decision.** Invest in distance-aware ETA, zone design and dispatch. Do not assume that every long delivery is a service failure. The service promise and the estimate must be aligned with the realistic distance.")

doc.add_heading("B2.3 Traffic Severity vs Average Delivery Time", level=3)
add_para(doc, "**What the visual shows.** A scatter plot of average delivery time against `traffic_level_score`. Higher traffic scores are associated with somewhat longer delivery times.")
add_table(doc,
    ["Traffic score", "Orders", "Average delivery time", "Delay rate", "Reading"],
    [
        ["1", "2,189", "86.18 min", "9.41%", "Lowest duration"],
        ["5", "1,451", "94.06 min", "9.65%", "Middle"],
        ["10", "815", "103.44 min", "10.92%", "Highest duration and delay rate"],
        ["Correlation", "15,000", "Pearson 0.163; Spearman 0.152", "Chi-square p = 0.825", "Weak; sparse categories"],
    ],
    widths=[1.0, 0.8, 1.55, 1.35, 1.2], font_size=8.2, align_center=True)
add_para(doc, "**Observation.** Average delivery time rises by about 17 minutes from score 1 to score 10, but the delay rate is not monotonic and the association is weak. The grouped chi-square test is not significant.")
add_para(doc, "**Business meaning.** Traffic may affect duration, but the current score is not precise enough to drive a rule. The definition and scale are undocumented. A better traffic variable would be time-varying, route-specific and linked to actual congestion.")
add_para(doc, "**Decision.** Use traffic as a monitoring input, not as a hard dispatch rule. Validate the score definition before building a model.")

doc.add_heading("B2.4 Weather Severity vs Average Delivery Time", level=3)
add_para(doc, "**What the visual shows.** A scatter plot of average delivery time against `weather_severity_score`. The pattern is weaker than traffic.")
add_table(doc,
    ["Weather score", "Orders", "Average delivery time", "Delay rate", "Reading"],
    [
        ["0", "809", "85.50 min", "9.15%", "Lowest duration"],
        ["5", "1,345", "93.31 min", "9.52%", "Middle"],
        ["10", "851", "101.12 min", "8.81%", "Highest duration, not highest delay rate"],
        ["Correlation", "15,000", "Pearson 0.136; Spearman 0.129", "Chi-square p = 0.174", "Weak; sparse categories"],
    ],
    widths=[1.0, 0.8, 1.55, 1.35, 1.2], font_size=8.2, align_center=True)
add_para(doc, "**Observation.** Weather shows a weak positive relationship with duration, but the delay rate does not rise consistently. The highest weather score has a lower delay rate than several middle scores.")
add_para(doc, "**Decision.** Do not use the current weather score to explain delays. Keep it as a contextual variable and improve the data before modelling.")

doc.add_heading("B2.5 Reported Delay Rate by Preparation Time", level=3)
add_table(doc,
    ["Preparation band", "Orders", "Dashboard value", "Corrected non-cancelled rate", "Average delivery time"],
    [
        ["0-10 min", "1,557", "10.52%", "9.20%", "73.92 min"],
        ["11-20 min", "2,642", "10.73%", "9.47%", "79.62 min"],
        ["21-30 min", "2,675", "10.62%", "8.82%", "88.54 min"],
        ["31-40 min", "2,710", "10.68%", "9.53%", "95.91 min"],
        ["Above 40 min", "5,416", "11.41%", "9.90%", "108.92 min"],
    ],
    widths=[1.25, 0.75, 1.25, 1.65, 1.5], font_size=8.2, align_center=True)
add_para(doc, "**Observation.** Preparation time is correlated with delivery time (r = 0.394, R-squared about 15.5%), but the corrected delay rate is nearly flat: 8.82% to 9.90%. The dashboard line looks steeper because it uses the mixed denominator.")
add_para(doc, "**Business meaning.** Slow preparation makes the whole journey longer, but it does not translate proportionally into the supplied delay flag. The estimate may already include preparation time, or the flag may be driven more by last-mile variation.")
add_para(doc, "**Decision.** Monitor preparation time by restaurant or partner, but do not set a blanket penalty based on this dataset. Collect restaurant IDs and promise-time data first.")

doc.add_heading("B2.6 Reported Delay Rate by Partner Experience", level=3)
add_table(doc,
    ["Experience group", "Orders", "Dashboard value", "Corrected non-cancelled rate", "Average delivery time"],
    [
        ["0-1 years", "975", "11.68%", "10.16%", "94.04 min"],
        ["1-3 years", "1,928", "10.89%", "9.18%", "93.67 min"],
        ["3-5 years", "2,000", "11.58%", "10.32%", "94.65 min"],
        ["5-8 years", "2,986", "10.68%", "9.51%", "93.80 min"],
        [">8 years", "7,111", "10.75%", "9.25%", "94.28 min"],
    ],
    widths=[1.3, 0.75, 1.15, 1.7, 1.5], font_size=8.2, align_center=True)
add_para(doc, "**Observation.** The corrected rates range from 9.18% to 10.32%, with no monotonic experience effect. The dashboard bars are close together and the differences are small. The correlation between experience and delivery time is 0.003, essentially zero.")
add_para(doc, "**Decision.** Do not use experience as a delay-risk rule. Use it for coaching and onboarding evaluation, with proper partner identifiers and more data.")

doc.add_heading("B2.7 Delivery Efficiency vs Delivery Time", level=3)
add_para(doc, "**What the visual shows.** A scatter plot of average delivery time against `delivery_efficiency_score`. The relationship is strongly negative: higher efficiency scores go with shorter delivery times.")
add_para(doc, "**Observation.** Pearson r = -0.819, and the simple R-squared is about 67.1%. This is the second strongest correlation in the project after distance.")
add_para(doc, "**Caution.** The score definition is not documented. A score that is built from delivery time will mechanically correlate with it. Until the formula is verified, the score should not be used as evidence that 'efficiency causes faster delivery'. It may be a useful composite KPI, but it is not an independent lever.")
add_para(doc, "**Decision.** Ask for the score formula and data lineage. If it is derived from delivery time, present it as an outcome, not a driver.")

# B3
doc.add_heading("B3. Customer and Finance", level=2)
add_image(doc, os.path.join(SHOT, "Customer_and_Financial_Analysis.jpg"), 6.3,
          "Figure 3. Customer and Finance page. Source: Screenshots/Customer_and_Financial_Analysis.jpg")
add_para(doc, "**Purpose.** This page connects operational performance to customer segments and money. It covers order value, customer rating, discounts, delivery fees, tips, premium status, promo use, customer ratings by delay status, refund rate by delay status and final amount by delay status.")

doc.add_heading("B3.1 KPI cards", level=3)
add_table(doc,
    ["KPI card", "Value", "Calculation", "Interpretation"],
    [
        ["Average Order Value", "113.95", "Mean of order_value", "Average basket before fees, discount and tip"],
        ["Average Customer Rating", "3.99", "Mean of customer_rating", "Near 4 on an inferred 5-point scale"],
        ["Total Discount", "223,988.72", "Sum of discount_amount", "About 13.1% of order value"],
        ["Average Delivery Fee", "7.49", "Mean of delivery_fee", "About 6.6% of order value"],
        ["Total Tips", "188,546.09", "Sum of tip_amount", "About 10.6% of final amount"],
    ],
    widths=[1.45, 1.05, 1.85, 2.25], font_size=8.2)
add_para(doc, "**Observation.** The average order value is 113.95 and the average final amount is 119.08. The difference comes from fees, discounts and tips. The total final amount across the dataset is 1,786,255.27 amount units.")
add_para(doc, "**Caution.** The source repository README uses a currency label, but the CSV has no currency field. This report therefore uses 'amount units' and does not calculate refund loss.")

doc.add_heading("B3.2 Delay Rate by Customer Segment", level=3)
add_table(doc,
    ["Segment", "Orders", "Dashboard value", "Corrected non-cancelled rate", "All-order rate", "Reading"],
    [
        ["Premium", "4,221", "11.33%", "10.03%", "9.88%", "Slightly higher"],
        ["Non-premium", "10,779", "10.76%", "9.28%", "9.31%", "Slightly lower"],
        ["Difference", "-", "+0.57 pp", "+0.75 pp", "+0.57 pp", "Not significant (p = 0.294)"],
    ],
    widths=[1.0, 0.75, 1.05, 1.6, 1.0, 1.3], font_size=8.2, align_center=True)
add_para(doc, "**Observation.** Premium customers have a slightly higher delay rate, but the difference is small and not statistically significant. The dashboard pie uses the mixed denominator, which exaggerates the gap.")
add_para(doc, "**Business meaning.** Premium status is not a strong delay-risk segment in this dataset. Premium customers do have a higher average order value (123.63 versus 110.16), so service recovery may still matter economically, but that is a value argument, not a delay-rate argument.")
add_para(doc, "**Decision.** Monitor premium service levels, but do not create a premium-only delay programme based on this evidence.")

doc.add_heading("B3.3 Delay Rate by Promo Use", level=3)
add_table(doc,
    ["Promo used", "Orders", "Dashboard value", "Corrected non-cancelled rate", "All-order rate", "Reading"],
    [
        ["No", "8,653", "11.03%", "9.54%", "9.57%", "Slightly higher"],
        ["Yes", "6,347", "10.79%", "9.44%", "9.33%", "Slightly lower"],
        ["Difference", "-", "+0.24 pp", "+0.10 pp", "+0.24 pp", "Not significant (p = 0.637)"],
    ],
    widths=[0.95, 0.75, 1.05, 1.6, 1.0, 1.3], font_size=8.2, align_center=True)
add_para(doc, "**Observation.** Promo use is essentially unrelated to delay. The average discount is also almost identical with and without promo (14.95 versus 14.92), which suggests the promo flag may not capture the actual discount mechanism. This is a data-definition issue worth verifying.")
add_para(doc, "**Decision.** Do not treat promo orders as a delay-risk segment. Verify what the promo flag represents before using it in campaign analysis.")

doc.add_heading("B3.4 Average Customer Rating by Delay Status", level=3)
add_table(doc,
    ["Delay status", "Orders", "Average rating", "Mann-Whitney p-value", "Reading"],
    [
        ["Delayed", "1,420", "4.01", "0.632", "No material difference"],
        ["Not delayed", "13,580", "3.99", "0.632", "No material difference"],
    ],
    widths=[1.2, 0.8, 1.2, 1.5, 2.0], font_size=8.2, align_center=True)
add_para(doc, "**Observation.** The average rating is 4.01 for delayed orders and 3.99 for non-delayed orders. The difference is not statistically significant. This is counterintuitive, but it is what the data shows.")
add_para(doc, "**Caution.** The rating scale and collection process are undocumented. The dataset may not include the customers who complained, or the rating may be collected at a different point in the journey. Do not conclude that customers do not care about delays.")
add_para(doc, "**Decision.** Keep customer rating as a monitoring metric, but do not use it to validate or invalidate the delay problem. Use complaint and refund data for that.")

doc.add_heading("B3.5 Refund Rate by Delay Status", level=3)
add_table(doc,
    ["Delay status", "Orders", "Refunds", "Refund rate", "Odds ratio", "Chi-square p-value"],
    [
        ["Delayed", "1,420", "179", "12.61%", "4.32", "1.27e-63"],
        ["Not delayed", "13,580", "439", "3.23%", "4.32", "1.27e-63"],
    ],
    widths=[1.2, 0.75, 0.75, 1.05, 1.0, 1.4], font_size=8.2, align_center=True)
add_para(doc, "**Observation.** This is the strongest association in the project. Delayed orders are about four times as likely to be refunded. The result is statistically significant with a very small p-value.")
add_para(doc, "**Important nuance.** 439 of the 618 refunds, or 71.0%, are not linked to a flagged delay. A refund strategy that only targets flagged delays would miss most refunds. The dataset does not include refund reasons, so the non-delay refunds may be due to missing items, quality issues, duplicate charges or other causes.")
add_para(doc, "**Decision.** Build a refund triage process that starts with flagged delayed orders but also captures a reason for every refund. Collect refund amounts to quantify the loss.")

doc.add_heading("B3.6 Average Final Amount Paid by Delay Status", level=3)
add_table(doc,
    ["Delay status", "Orders", "Average order value", "Average final amount", "Average tip"],
    [
        ["Delayed", "1,420", "113.60", "118.39", "12.60"],
        ["Not delayed", "13,580", "113.99", "119.16", "12.57"],
    ],
    widths=[1.2, 0.8, 1.35, 1.35, 1.1], font_size=8.2, align_center=True)
add_para(doc, "**Observation.** Delayed orders are not materially different in order value, final amount or tip. The financial difference is small and is not the main story. The main financial exposure is the refund rate and the unknown refund amount, not the basket size.")
add_para(doc, "**Decision.** Do not claim that delayed orders are more valuable or less valuable. Collect refund amounts and delivery costs before calculating net impact.")

# Section C
doc.add_heading("C. Major Business Insights", level=1)

doc.add_heading("C1. The delay definition is the first business issue", level=2)
add_para(doc, "The project contains three different ways to describe delay:", bold=False)
add_table(doc,
    ["Definition", "Formula", "Count", "Rate", "Best use"],
    [
        ["Supplied delay flag", "delayed_delivery_flag = true", "1,420", "9.47% of all orders", "Headline service flag"],
        ["Non-cancelled delay flag", "delayed flag among non-cancelled orders", "1,234", "9.49% of 12,997", "Operational denominator"],
        ["Calculated delay flag", "delivery_time_difference > 0", "7,165", "47.77% of all orders", "Estimate-miss diagnostic"],
        ["1-10 minute late, not flagged", "0 < difference <= 10", "5,745", "38.30% of all orders", "Tolerance-band analysis"],
    ],
    widths=[1.55, 1.85, 0.75, 1.3, 1.35], font_size=8.2, align_center=True)
add_para(doc, "The supplied flag is not arbitrary: every flagged order has a difference of at least 11 minutes, and every unflagged order has a difference of 10 minutes or less. That is a clear 11-minute tolerance. The calculated flag is a broad diagnostic that treats any positive difference as late.")
add_callout(doc, "Why this matters",
    "If one team reports 9.47% and another reports 47.77%, both can be technically correct but operationally confusing. "
    "The fix is not analytical. It is a definition and governance fix: publish one headline definition, one operational definition and one diagnostic definition, with the denominator stated on every chart.")
add_para(doc, "**Recommendation.** Adopt three labels: 'flagged delay rate' (9.47% all orders or 9.49% non-cancelled), 'estimate-miss rate' (47.77%) and 'tolerance-band late rate' (1-10 minutes, 5,745 orders). Use the flagged rate for service reviews and the estimate-miss rate for ETA quality.")

doc.add_heading("C2. Time patterns are visible but not statistically strong", level=2)
add_para(doc, "The dashboard shows month, hour and city patterns. The tests do not support strong claims:", bold=False)
add_table(doc,
    ["Dimension", "Observed range", "Test", "Result", "Interpretation"],
    [
        ["Month", "8.43% to 10.73% all-order", "Chi-square, 11 df", "p = 0.500", "No significant seasonal effect"],
        ["Hour", "7.68% to 12.25% all-order", "Chi-square, 23 df", "p = 0.343", "No significant hourly effect"],
        ["Day code", "8.89% to 10.54% all-order", "Chi-square, 5 df", "p = 0.137", "Suggestive, not significant"],
        ["City tier", "9.05% to 9.75% all-order", "Chi-square, 2 df", "p = 0.462", "No significant city effect"],
        ["Festival/weekend", "9.46% vs 9.49% all-order", "Chi-square, 1 df", "p = 0.985", "No effect"],
    ],
    widths=[1.1, 1.7, 1.35, 0.95, 1.6], font_size=8.2, align_center=True)
add_para(doc, "**Business meaning.** The platform should monitor time patterns, but it should not launch a large seasonal or city programme based on this dataset. A small peak-hour pilot is still justified because the operational hypothesis is plausible and the cost of learning is low.")
add_para(doc, "**Data caveat.** The day-of-week field has only six values, and code 1 contains 4,306 orders, or 28.7% of the dataset. The mapping from code to weekday is undocumented. Day-of-week analysis is exploratory only.")

doc.add_heading("C3. Distance is the dominant operational correlate", level=2)
add_para(doc, "Distance has the strongest relationship with delivery time:", bold=False)
add_bullets(doc, [
    "Pearson correlation: 0.864.",
    "Spearman correlation: 0.871.",
    "Simple R-squared: 74.6%.",
    "Average delivery time: 46.40 minutes at 0-2 km, 112.95 minutes above 15 km.",
    "Average distance: 20.13 km.",
])
add_para(doc, "The reported delay rate is much flatter than the duration curve. The corrected rate rises from 6.03% at 0-2 km to 9.76% above 15 km. This is an important distinction: distance drives duration, but the estimate already accounts for much of the distance effect. Long deliveries are not automatically service failures.")
add_para(doc, "**Operational implication.** The first lever is not 'make every delivery faster'. It is 'make the promise and the dispatch plan match the distance'. That means zone design, realistic ETAs, batching rules and capacity planning. The data supports this direction, but it does not prove the size of the improvement.")
add_para(doc, "**What would change this conclusion.** If a future dataset shows that delay rate is flat across distance even after controlling for estimate error, then distance is less actionable. If it shows a steep delay-rate gradient, then distance-based interventions become more urgent.")

doc.add_heading("C4. Preparation time matters, but it is not the main delay lever", level=2)
add_para(doc, "Preparation time is correlated with delivery time (r = 0.394), and the average delivery time rises from 73.92 minutes in the 0-10 minute band to 108.92 minutes in the above-40 minute band. That is a real duration effect.")
add_para(doc, "However, the corrected delay rate is nearly flat across preparation bands: 9.20%, 9.47%, 8.82%, 9.53% and 9.90%. The pattern is not monotonic and the differences are small. The dashboard's steeper line is an artefact of the mixed denominator.")
add_para(doc, "**Business implication.** Preparation time is worth monitoring at restaurant or partner level, but the dataset does not contain restaurant IDs, so partner-level accountability is not possible. A blanket penalty on preparation time would be premature.")
add_para(doc, "**What to do.** Collect restaurant and partner IDs, promised preparation times and actual ready times. Then measure the gap between promised and actual ready time, not just the raw preparation duration.")

doc.add_heading("C5. Traffic and weather are weak, and their definitions are unverified", level=2)
add_para(doc, "Traffic and weather scores are the most intuitive explanations for delay, but the data does not support a strong claim:", bold=False)
add_table(doc,
    ["Variable", "Pearson with delivery time", "Spearman", "Delay-status test", "Conclusion"],
    [
        ["Traffic score", "0.163", "0.152", "p = 0.825 (raw; sparse)", "Weak association"],
        ["Weather score", "0.136", "0.129", "p = 0.174 (raw; sparse)", "Weak association"],
    ],
    widths=[1.2, 1.65, 0.9, 1.5, 1.35], font_size=8.2, align_center=True)
add_para(doc, "Average delivery time does rise with the scores: traffic score 1 is 86.18 minutes and score 10 is 103.44 minutes; weather score 0 is 85.50 minutes and score 10 is 101.12 minutes. But the delay rate is not consistently higher, and the scores are likely coarse summaries.")
add_para(doc, "**Data caveat.** The definitions and scales are undocumented. A score of 10 may mean different things in different cities or times. The analysis should not be used to build a traffic or weather rule until the source and definition are verified.")
add_para(doc, "**Recommendation.** Keep traffic and weather as contextual variables in a future model. Do not use them as the primary explanation in a client presentation.")

doc.add_heading("C6. Refunds are the strongest customer-finance association", level=2)
add_para(doc, "The refund result is the clearest customer-finance signal in the project:", bold=False)
add_bullets(doc, [
    "Delayed orders: 179 refunds out of 1,420, or 12.61%.",
    "Non-delayed orders: 439 refunds out of 13,580, or 3.23%.",
    "Odds ratio: 4.32.",
    "Chi-square p-value: 1.27e-63.",
    "Refunds not linked to a flagged delay: 439 of 618, or 71.0%.",
    "Cancelled and refunded orders: 78.",
])
add_para(doc, "This is a strong association, not proof that delay causes refunds. The dataset does not include refund reasons. The non-delayed refunds may be due to missing items, food quality, duplicate charges, customer change of mind or other causes.")
add_para(doc, "**Business implication.** A refund triage process should prioritise flagged delayed orders because they have a much higher refund rate, but it must also capture reasons for the larger group of non-delayed refunds. Without refund amounts, the financial return cannot be calculated.")
add_para(doc, "**What would change this conclusion.** If refund reasons show that most delayed-order refunds are automatic compensation rather than customer-requested, the process fix may be policy design rather than service recovery. If refund amounts are small, the financial priority may be lower than the customer-experience priority.")

doc.add_heading("C7. Cancellations and customer ratings do not move with the supplied delay flag", level=2)
add_para(doc, "Two common assumptions are not supported:", bold=False)
add_table(doc,
    ["Assumption", "Test", "Result", "Interpretation"],
    [
        ["Delayed orders are more likely to be cancelled", "Cancellation rate by delay flag", "13.10% vs 13.38%; p = 0.798", "No association"],
        ["Delayed orders have lower customer ratings", "Mann-Whitney on customer_rating", "4.01 vs 3.99; p = 0.632", "No material difference"],
    ],
    widths=[2.0, 1.65, 1.65, 1.3], font_size=8.2)
add_para(doc, "**Business meaning.** Cancellation and customer rating are separate problems in this dataset. The platform should not assume that fixing the supplied delay flag will automatically fix cancellations or ratings. It may still improve the customer experience, but the data does not prove the link.")
add_para(doc, "**Caution.** The rating scale and collection process are undocumented. The dataset may not capture the customers who complained. Absence of a statistical relationship is not evidence that customers are indifferent.")

doc.add_heading("C8. Financial impact cannot be calculated from this dataset", level=2)
add_para(doc, "The dataset contains order value, delivery fee, discount, tip and final amount, but it does not contain refund amount, delivery cost, compensation cost or customer lifetime value. The financial identity holds for 14,850 non-missing rows, but that is an accounting identity, not a profit calculation.")
add_table(doc,
    ["Metric", "Value", "What it is", "What it is not"],
    [
        ["Average order value", "113.95", "Mean of order_value", "Not profit"],
        ["Average final amount", "119.08", "Mean of final_amount_paid", "Not revenue after refunds"],
        ["Total final amount", "1,786,255.27", "Sum of final_amount_paid", "Not net revenue"],
        ["Total discounts", "223,988.72", "Sum of discount_amount", "Not necessarily promotional cost"],
        ["Total tips", "188,546.09", "Sum of tip_amount", "Not platform revenue"],
        ["Total delivery fees", "112,402.96", "Sum of delivery_fee", "Not delivery cost"],
    ],
    widths=[1.45, 1.25, 2.1, 1.9], font_size=8.2, align_center=True)
add_para(doc, "**Conclusion.** The project can describe the financial profile of orders, but it cannot calculate refund loss, delivery cost, contribution margin or ROI. Those require additional data.")

# Section D
doc.add_heading("D. Business Decisions", level=1)
add_para(doc, "This section converts the evidence into decisions. Each decision states the evidence, the decision, what would change the decision and the data needed. The decisions are deliberately separated from the recommendations so that a client can see the logic before the action plan.")

decisions = [
    ("D1. Fix the delay definition before setting a target",
     "Two dashboard measures produce 9.47% and 10.93%; the corrected non-cancelled rate is 9.49%; the calculated estimate-miss rate is 47.77%.",
     "Adopt one headline flagged-delay rate and publish the denominator. Use the estimate-miss rate as a separate diagnostic. Update the Power BI measure so the numerator and denominator cover the same orders.",
     "A clear operations definition from the client that says which orders are eligible and what tolerance counts as late.",
     "None beyond a definition workshop and a measure fix."),
    ("D2. Prioritise distance-aware ETA and dispatch",
     "Distance correlation 0.864; average delivery time 46.40 minutes at 0-2 km versus 112.95 minutes above 15 km; distance explains about 74.6% of delivery-time variance.",
     "Invest in realistic zone-based ETAs and dispatch rules before investing in broad traffic or weather models.",
     "Evidence that delay rate is not flat after controlling for estimate error, or a pilot showing that distance-based ETA does not improve on-time performance.",
     "Route, zone, dispatch and promise-time data."),
    ("D3. Treat preparation time as a monitoring metric, not a blanket penalty",
     "Preparation time correlates with delivery time (r = 0.394), but the corrected delay rate is nearly flat across preparation bands (8.82% to 9.90%).",
     "Monitor preparation time by restaurant or partner, but do not apply a blanket penalty until restaurant IDs and promised ready times are available.",
     "A partner-level analysis showing a consistent preparation-to-delay link.",
     "Restaurant ID, partner ID, promised ready time and actual ready time."),
    ("D4. Build a refund triage process",
     "Refund rate is 12.61% for delayed orders versus 3.23% for non-delayed orders; odds ratio 4.32; 71% of refunds are not linked to a flagged delay.",
     "Prioritise flagged delayed orders for service recovery, but capture a reason for every refund and route non-delay refunds to the right team.",
     "Refund reasons showing that the delay association is spurious, or refund amounts too small to justify the process cost.",
     "Refund reason, refund amount, compensation cost and resolution time."),
    ("D5. Run a small peak-hour capacity pilot",
     "22:00 has the highest observed delay rate (12.25%), followed by 13:00 (10.79%) and 21:00 (11.20%); the overall hourly test is not significant (p = 0.343).",
     "Run a limited staffing or dispatch pilot at 22:00 and 13:00 with a comparison period, and measure the effect on delay, duration, cancellation and refund.",
     "A pilot that shows no repeatable improvement, or a cost per avoided delay that is higher than the value of the improvement.",
     "Hourly staffing, order volume, courier supply and cost data."),
    ("D6. Do not use traffic, weather or efficiency scores as causal rules yet",
     "Traffic r = 0.163, weather r = 0.136, efficiency r = -0.819 but definition undocumented; traffic and weather delay tests are not significant.",
     "Use these variables for context and monitoring, not for hard operational rules or performance penalties.",
     "A validated data dictionary and a model that shows incremental predictive value.",
     "Score definitions, source systems, time-varying route data and efficiency formula."),
    ("D7. Fix the SQL pipeline and dashboard measure",
     "SQL result tables sum to 11,099 rows; boolean flags appear to be text, producing 0.00% delay and refund rates; dashboard charts use a mixed denominator.",
     "Re-import the full 15,000-row file, cast booleans explicitly, rerun the 20 queries and update the Power BI measures. Treat the current SQL output document as a draft, not an authoritative result.",
     "A clean rerun that reproduces 15,000 rows and the Python rates.",
     "Database access, import logs and a documented data type map."),
    ("D8. Collect the missing data needed for the next phase",
     "No restaurant ID, partner ID, customer ID, city, refund amount, refund reason, delivery cost or complaint record.",
     "Create a data collection roadmap before promising financial impact, partner accountability or causal conclusions.",
     "A business decision that the current descriptive analysis is sufficient for a limited operational pilot.",
     "Operations master data, finance refund data, customer service reasons and cost data."),
]
for title, evidence, decision, change, data in decisions:
    doc.add_heading(title, level=2)
    add_table(doc,
        ["Element", "Detail"],
        [
            ["Evidence", evidence],
            ["Decision", decision],
            ["What would change the decision", change],
            ["Data needed", data],
        ],
        widths=[1.55, 5.1], font_size=8.6)

# Section E
doc.add_heading("E. Recommendations", level=1)
add_para(doc, "The recommendations are prioritised by evidence strength and implementation cost. High-priority items can start with the current data. Medium-priority items need a small pilot or a measure fix. Future items need new data.")

add_table(doc,
    ["Priority", "Recommendation", "Why now", "Success measure", "Data needed"],
    [
        ["High", "E1. Standardise delay definitions and fix the dashboard measure", "Two numbers are in circulation; charts are not comparable", "One headline rate; charts match KPI", "Definition workshop"],
        ["High", "E2. Distance-aware ETA and dispatch", "Distance is the strongest duration correlate", "On-time rate by distance band; ETA error", "Route, zone, dispatch data"],
        ["High", "E3. Refund triage for delayed orders", "Refund rate 12.61% vs 3.23%", "Refund rate, resolution time, repeat refunds", "Refund reason and amount"],
        ["Medium", "E4. Peak-hour capacity pilot at 22:00 and 13:00", "Highest observed delay rates", "Delay rate and cost per avoided delay", "Staffing and courier supply"],
        ["Medium", "E5. Preparation-time monitoring by partner", "Duration link, weak delay link", "Ready-time gap by partner", "Restaurant and partner IDs"],
        ["Medium", "E6. Segment monitoring, not segment targeting", "Premium and promo differences are not significant", "Segment dashboards with confidence intervals", "None"],
        ["Medium", "E7. Dashboard usability and data literacy", "No slicers; mixed denominators; confusing labels", "User testing; fewer definition questions", "None"],
        ["Future", "E8. Data collection and SQL repair", "Missing cost, reason and identifier data; SQL output incomplete", "Clean 15,000-row SQL rerun; data dictionary", "Database and finance access"],
    ],
    widths=[0.7, 1.8, 1.55, 1.4, 1.2], font_size=8.0)

recs = [
    ("E1. Standardise the delay definition and fix the dashboard measure",
     "Create a one-page definition sheet with three metrics: flagged delay rate (headline), non-cancelled flagged delay rate (operational) and estimate-miss rate (diagnostic). State the numerator, denominator and tolerance on every chart. Replace the chart measure with a consistent eligible-order measure, or relabel the chart as a different metric.",
     "Two measures currently produce 9.47% and 10.93%. The city chart shows 10.78%, 10.46% and 11.23%, while the corrected rates are 9.42%, 9.20% and 9.68%.",
     "1) Agree definitions with operations and customer experience. 2) Update the DAX measure. 3) Add a denominator note to each visual. 4) Reconcile the KPI card and charts. 5) Publish a one-page metric dictionary.",
     "One headline rate; chart values match the KPI; zero definition questions in the first review.",
     "None."),
    ("E2. Use distance-aware ETA and dispatch",
     "Build or refine zone-based ETAs using distance, historical duration and time of day. Review dispatch rules for long-distance orders. Set service promises that reflect the distance band rather than a single promise for all orders.",
     "Distance correlation 0.864; average delivery time 46.40 minutes at 0-2 km versus 112.95 minutes above 15 km; distance explains about 74.6% of delivery-time variance.",
     "1) Map orders to distance bands. 2) Compare promised, estimated and actual duration. 3) Identify bands with the largest ETA error. 4) Adjust ETA and dispatch rules. 5) Monitor on-time rate and ETA error by band.",
     "On-time rate by distance band; mean absolute ETA error; late-minute severity.",
     "Route, zone, dispatch and promise-time data."),
    ("E3. Build a refund triage process",
     "Create a triage queue for flagged delayed orders with refunds. Capture a reason for every refund. Route non-delay refunds to the appropriate team. Use the reason data to separate service failure from food quality, missing items, duplicate charges and customer change of mind.",
     "Refund rate 12.61% for delayed orders versus 3.23% for non-delayed orders; odds ratio 4.32; 71% of refunds are not linked to a flagged delay.",
     "1) Define refund reasons. 2) Add reason and amount fields. 3) Build a triage queue. 4) Set service-level targets. 5) Review weekly.",
     "Refund rate by reason; resolution time; repeat refund rate; refund amount.",
     "Refund reason, refund amount, compensation cost and resolution time."),
    ("E4. Run a peak-hour capacity pilot",
     "Select two or three high-volume slots, especially 22:00 and 13:00. Add courier or kitchen capacity in a limited area for a defined period. Compare with a matched control period. Measure delay, duration, cancellation and refund.",
     "22:00 has the highest observed delay rate (12.25%), followed by 13:00 (10.79%) and 21:00 (11.20%). The overall hourly test is not significant (p = 0.343), so this is a pilot, not a proven intervention.",
     "1) Pick slots and areas. 2) Define the change. 3) Set a comparison period. 4) Measure before and after. 5) Stop or scale based on results.",
     "Delay rate; average delivery time; cancellation rate; refund rate; cost per avoided delay.",
     "Hourly staffing, order volume, courier supply and cost data."),
    ("E5. Monitor preparation time by partner",
     "Collect restaurant and partner IDs. Measure promised versus actual ready time. Use the gap, not the raw preparation time, to coach partners. Avoid a blanket penalty until the partner-level evidence is available.",
     "Preparation time correlates with delivery time (r = 0.394), but the corrected delay rate is nearly flat across preparation bands (8.82% to 9.90%).",
     "1) Add partner IDs. 2) Capture promised ready time. 3) Build a partner scorecard. 4) Coach the worst gaps. 5) Review after 8-12 weeks.",
     "Ready-time gap; delivery time; delay rate by partner.",
     "Restaurant ID, partner ID, promised ready time and actual ready time."),
    ("E6. Monitor segments without over-targeting",
     "Keep premium, promo and festival views in the dashboard, but show confidence intervals and the corrected denominator. Do not create segment-specific delay programmes until a larger sample or a controlled test shows a meaningful difference.",
     "Premium 10.03% versus non-premium 9.28% (p = 0.294); promo 9.44% versus 9.54% (p = 0.637); festival 9.39% versus 9.52% (p = 0.985).",
     "1) Add confidence intervals. 2) Add sample sizes. 3) Review quarterly. 4) Escalate only if the gap is stable and material.",
     "Segment gap with confidence interval; no false positives.",
     "None."),
    ("E7. Improve dashboard usability",
     "Add slicers for month, city tier, premium status and delay status. Add a denominator note to each visual. Rename measures so that `Delay_rate`, `Delay Percentage` and `Delay_Percentage` cannot be confused. Add a data-quality page with the reconciliation notes.",
     "The report has no slicers, three similarly named delay measures and a mixed denominator in several charts.",
     "1) Rename measures. 2) Add slicers. 3) Add notes. 4) User-test with three stakeholders. 5) Publish a short guide.",
     "Time to answer a standard question; number of definition questions.",
     "None."),
    ("E8. Repair the SQL pipeline and collect missing data",
     "Re-import the full 15,000-row cleaned file, cast booleans explicitly, rerun the 20 queries and replace the SQL results document. Then add the missing fields needed for financial and partner analysis.",
     "SQL result tables sum to 11,099 rows and show 0.00% delay and refund rates because the flags appear to be text.",
     "1) Fix the import. 2) Add a data type map. 3) Rerun and reconcile to Python. 4) Add refund amount, reason, partner ID, restaurant ID and cost fields.",
     "SQL row count 15,000; rates match Python; data dictionary complete.",
     "Database access, finance data and operations master data."),
]
for title, what, why, steps, success, data in recs:
    doc.add_heading(title, level=2)
    add_table(doc,
        ["Element", "Detail"],
        [
            ["Recommendation", what],
            ["Why", why],
            ["Implementation", steps],
            ["Success measure", success],
            ["Data required", data],
        ],
        widths=[1.55, 5.1], font_size=8.6)

# Section F
doc.add_heading("F. Business Value", level=1)
add_para(doc, "The business value of this project is not a single financial number. It comes from four value drivers, each with a different evidence strength.")
add_table(doc,
    ["Value driver", "What changes", "Evidence strength", "How to measure"],
    [
        ["Clearer performance management", "One delay definition; comparable charts; fewer conflicting reports", "High: definition issue is proven", "One headline rate; zero reconciliation errors"],
        ["Better ETA and dispatch", "More realistic promises; fewer avoidable late deliveries", "Medium: strong distance correlation, observational", "On-time rate; ETA error; late-minute severity"],
        ["Faster refund handling", "Delayed orders prioritised; reasons captured; repeat contacts reduced", "Medium: strong refund association, no amounts", "Refund rate; resolution time; repeat refund rate"],
        ["Better capacity planning", "Targeted peak-hour pilot; evidence-based staffing", "Low to medium: observed peaks, not significant", "Delay rate and cost per avoided delay"],
        ["Better data for the next phase", "Partner, restaurant, refund and cost data available", "High: gaps are documented", "Data completeness; model lift; auditability"],
    ],
    widths=[1.35, 2.2, 1.75, 1.4], font_size=8.2)
add_callout(doc, "Value caution",
    "Do not attach a currency value to avoided refunds or avoided delays from this dataset. Refund amounts, delivery costs and compensation costs are missing. "
    "The correct claim is that the project identifies where value is likely to sit and what data is needed to measure it, not that it has already quantified the value.")

add_para(doc, "A practical value measurement plan:", bold=True)
add_bullets(doc, [
    "Baseline the current flagged delay rate, non-cancelled delay rate, estimate-miss rate, refund rate and average delivery time by distance band.",
    "Add a reason and amount to every refund, then calculate refund loss and resolution cost.",
    "Pilot one distance-aware ETA change and one peak-hour capacity change, each with a comparison group or period.",
    "Measure the change in on-time rate, late-minute severity, refund rate and cost per order.",
    "Report the result with a confidence interval and a clear statement of what cannot be attributed to the intervention.",
])

# Section G
doc.add_heading("G. Data Limitations and Further Analysis", level=1)
doc.add_heading("G1. Dataset limitations", level=2)
add_table(doc,
    ["Limitation", "Why it matters", "Workaround used", "What is needed"],
    [
        ["No restaurant ID or name", "Cannot measure restaurant-level delays", "Used preparation time as a proxy", "Restaurant master data"],
        ["No delivery partner ID", "Cannot measure partner-level performance", "Used experience and efficiency scores", "Partner master data"],
        ["No customer ID", "Cannot measure repeat behaviour or lifetime value", "Used order-level analysis", "Customer ID and history"],
        ["No city or zone", "City tier is too coarse", "Used city tier codes 1-3", "City, zone and postcode"],
        ["No full timestamp", "Cannot analyse date, seasonality or exact peak windows", "Used hour, day code and month", "Order, pickup and delivery timestamps"],
        ["No refund amount", "Cannot calculate refund loss", "Used refund flag only", "Refund amount and compensation"],
        ["No refund reason", "Cannot explain the 71% of refunds outside the delay flag", "Flagged the gap", "Reason codes"],
        ["No delivery cost", "Cannot calculate margin or ROI", "Used fees as a proxy, not cost", "Cost per order and cost per delivery"],
        ["No complaint records", "The delay flag is not a complaint count", "Called it the supplied delay flag", "Complaint and contact data"],
        ["Undocumented score definitions", "Traffic, weather and efficiency scores are hard to interpret", "Treated them as contextual", "Data dictionary and source systems"],
        ["Six weekday codes", "Day-of-week analysis is incomplete", "Treated as exploratory", "Full seven-day mapping"],
        ["Bounded/curated values", "Generalisation to a live platform is uncertain", "Used descriptive language", "Production data validation"],
    ],
    widths=[1.35, 2.05, 1.75, 1.55], font_size=7.9)

doc.add_heading("G2. Method limitations", level=2)
add_bullets(doc, [
    "**Observational design.** No experiment or random assignment. Correlations are not causal effects.",
    "**Multiple comparisons.** Many tests were run. A single p-value near 0.05 should not be over-interpreted. The strong refund result survives this concern; the time patterns do not.",
    "**Chi-square assumptions.** Some tests use many sparse categories, especially traffic and weather. Their raw p-values are reported with that caveat. Correlation is the more stable summary for these scores.",
    "**Mean imputation.** The 150 missing rows are filled with the column mean. This preserves the mean but reduces variance and creates the 150-row financial mismatch.",
    "**Flag definition.** The supplied flag behaves like an 11-minute threshold. It is not a customer complaint count and not a universal service standard.",
    "**Dashboard measure.** Several charts use a mixed denominator. The corrected rates in this report are the reliable ones.",
    "**SQL output.** The SQL results document is based on 11,099 rows and text-typed booleans. It is not used for final rates.",
])

doc.add_heading("G3. Not available / requires verification", level=2)
add_table(doc,
    ["Item", "Status", "Why it matters"],
    [
        ["Dataset licence", "Not identified", "Commercial reuse and publication rights"],
        ["Currency", "Not documented in CSV", "Financial interpretation; source README uses a label but the CSV does not"],
        ["City tier definitions", "Not documented", "Location interpretation"],
        ["Traffic score definition", "Not documented", "Operational interpretation"],
        ["Weather score definition", "Not documented", "Operational interpretation"],
        ["Efficiency score formula", "Not documented", "Causal interpretation"],
        ["Weekday code mapping", "Not documented", "Day-of-week interpretation"],
        ["Refund amount", "Not available", "Financial loss and ROI"],
        ["Refund reason", "Not available", "Root cause of refunds"],
        ["Delivery cost", "Not available", "Margin and unit economics"],
        ["Complaint records", "Not available", "Customer pain intensity"],
        ["Restaurant/partner IDs", "Not available", "Accountability and coaching"],
        ["Full timestamps", "Not available", "Exact peak and seasonality analysis"],
    ],
    widths=[2.0, 1.6, 3.05], font_size=8.2)

doc.add_heading("G4. Further analysis", level=2)
add_bullets(doc, [
    "Rebuild the delay measure in Power BI and add a denominator note to every visual.",
    "Re-import the full dataset into MySQL, cast booleans, and reconcile all 20 queries to Python.",
    "Add refund reason and amount fields, then model refund probability and refund loss separately.",
    "Add restaurant, partner, city and zone IDs, then run a multilevel or fixed-effects analysis.",
    "Add timestamps, then analyse exact peak windows, preparation-to-pickup gaps and delivery-to-door gaps.",
    "Run a controlled pilot for distance-aware ETA and peak-hour capacity, with a pre-registered success measure.",
    "Validate the traffic, weather and efficiency score definitions before using them in any model.",
    "Test whether the 11-minute threshold is the right service standard, using complaint and refund data.",
])

# Section H
doc.add_heading("H. Final Client Presentation", level=1)
add_para(doc, "This section is written as a short client-ready narrative. It can be used as the speaking track for a 15-minute presentation.")

doc.add_heading("H1. Five findings", level=2)
add_bullets(doc, [
    "**The headline delay rate is about 9.5%.** It is 9.47% across all 15,000 orders and 9.49% across the 12,997 non-cancelled orders. The result is stable.",
    "**The 47.77% estimate-miss rate is a different metric.** 7,165 orders took longer than estimated, but 5,745 were only 1-10 minutes late. The supplied flag uses an 11-minute tolerance.",
    "**Distance is the strongest operational correlate.** Average delivery time rises from 46.40 minutes at 0-2 km to 112.95 minutes above 15 km. The reported delay rate rises much less because the estimate already accounts for distance.",
    "**Refunds are strongly associated with the supplied delay flag.** The refund rate is 12.61% for delayed orders versus 3.23% for non-delayed orders. But 71% of refunds are not linked to a flagged delay, and refund amounts are missing.",
    "**The dashboard and SQL outputs need reconciliation.** The dashboard uses a mixed denominator in several charts, and the SQL result document is based on 11,099 rows with text-typed booleans.",
])

doc.add_heading("H2. Five decisions", level=2)
add_bullets(doc, [
    "Approve one delay definition and one headline rate before setting any target.",
    "Prioritise distance-aware ETA and dispatch over broad traffic or weather interventions.",
    "Build a refund triage process for flagged delayed orders, with reason and amount capture.",
    "Run a small peak-hour capacity pilot at 22:00 and 13:00, with a proper comparison period.",
    "Fund the data collection needed for refund loss, partner accountability and causal testing.",
])

doc.add_heading("H3. Five recommendations", level=2)
add_bullets(doc, [
    "Fix the measure and the dashboard labels this month.",
    "Launch a distance-band ETA review and a long-distance dispatch review.",
    "Add refund reason and amount fields, then triage delayed-order refunds.",
    "Pilot peak-hour capacity in a limited area and measure the result.",
    "Repair the SQL import and publish a data dictionary before the next analysis phase.",
])

doc.add_heading("H4. 30-60-90 day plan", level=2)
add_table(doc,
    ["Window", "Actions", "Owner", "Success measure"],
    [
        ["Days 0-30", "Definition workshop; fix Power BI measure; rename measures; add denominator notes; repair SQL import", "Analytics and operations", "One headline rate; charts match; SQL row count 15,000"],
        ["Days 31-60", "Distance-band ETA review; refund reason and amount capture; dashboard slicers; user testing", "Operations, finance and analytics", "ETA error baseline; refund reason completeness; user feedback"],
        ["Days 61-90", "Peak-hour pilot; partner preparation monitoring; review results; decide scale or stop", "Operations and analytics", "Pilot effect with confidence interval; decision memo"],
    ],
    widths=[1.0, 3.2, 1.3, 1.2], font_size=8.2)

doc.add_heading("H5. Closing statement", level=2)
add_para(doc, "The platform does not have a single, simple delay crisis. It has a measurement problem, a distance-planning problem and a refund-handling problem. The delay rate is about 9.5%, and it is not concentrated in a city tier, a customer segment or a festival period. Distance is the dominant driver of duration. Refunds are strongly associated with the supplied delay flag, but most refunds sit outside it. The next step is to fix the definitions, protect the distance-aware ETA, build a refund triage process and collect the missing cost and reason data. That sequence gives the business a credible path from insight to measurable improvement without overstating what the current data can prove.")

# Appendix
doc.add_heading("Appendix A. Metric Definitions", level=1)
add_table(doc,
    ["Metric", "Definition", "Value", "Use"],
    [
        ["Total orders", "COUNT(order_id)", "15,000", "Volume"],
        ["Flagged delay rate, all orders", "delayed_delivery_flag = true / all orders", "9.47%", "Headline"],
        ["Flagged delay rate, non-cancelled", "delayed flag / non-cancelled orders", "9.49%", "Operational"],
        ["Estimate-miss rate", "delivery_time_difference > 0 / all orders", "47.77%", "Diagnostic"],
        ["1-10 minute late, unflagged", "0 < difference <= 10", "5,745 (38.30%)", "Tolerance band"],
        ["Cancellation rate", "cancellation_flag = true / all orders", "13.35%", "Service"],
        ["Refund rate", "refund_flag = true / all orders", "4.12%", "Finance"],
        ["Refund rate, delayed", "refund flag / delayed orders", "12.61%", "Customer-finance"],
        ["Refund rate, non-delayed", "refund flag / non-delayed orders", "3.23%", "Customer-finance"],
        ["Average delivery time", "Mean of delivery_time_minutes", "94.14 min", "Operations"],
        ["Average distance", "Mean of delivery_distance_km", "20.13 km", "Operations"],
        ["Average preparation time", "Mean of preparation_time_minutes", "32.75 min", "Operations"],
        ["Average order value", "Mean of order_value", "113.95", "Finance"],
        ["Average final amount", "Mean of final_amount_paid", "119.08", "Finance"],
        ["Total final amount", "Sum of final_amount_paid", "1,786,255.27", "Finance"],
    ],
    widths=[1.55, 2.2, 1.15, 1.75], font_size=8.0)

doc.add_heading("Appendix B. Reconciliation of Sources", level=1)
add_table(doc,
    ["Source", "Rows", "Delay count", "Delay rate", "Status"],
    [
        ["Raw CSV", "15,000", "1,420", "9.47%", "Authoritative raw file"],
        ["Cleaned CSV", "15,000", "1,420", "9.47%", "Authoritative analysis file"],
        ["Python notebooks", "15,000", "1,420", "9.47%", "Consistent"],
        ["Excel results report", "15,000", "1,420", "9.47%", "Consistent for checked tables"],
        ["Power BI model", "15,000", "1,420", "9.47% / 10.93%", "KPI consistent; chart measure mixed"],
        ["SQL results document", "11,099", "1,054", "9.50%", "Incomplete import; do not use for final rates"],
    ],
    widths=[1.6, 0.8, 0.95, 1.2, 2.1], font_size=8.2, align_center=True)
add_para(doc, "The SQL results document contains 11,099 rows across every stored table. The flag-combination table sums to 11,099. The delay percentage columns show 0.00 because the boolean flags appear to have been imported as text. The SQL scripts themselves are valid; the execution environment needs repair.")
add_para(doc, "The Power BI model contains 15,000 rows. The `Delay_rate` card is 9.47%. The `Delay Percentage` and `Delay_Percentage` measures produce 10.93% overall because they divide all delayed orders by non-cancelled orders. The corrected non-cancelled rate is 9.49%.")

doc.add_heading("Appendix C. Statistical Test Summary", level=1)
add_table(doc,
    ["Test", "Variables", "Statistic", "p-value", "Conclusion"],
    [
        ["Chi-square", "City tier vs delay flag", "1.546", "0.462", "No association"],
        ["Chi-square", "Festival vs delay flag", "0.000", "0.985", "No association"],
        ["Chi-square", "Premium vs delay flag", "1.100", "0.294", "No association"],
        ["Chi-square", "Promo vs delay flag", "0.222", "0.637", "No association"],
        ["Chi-square", "Hour vs delay flag", "25.133", "0.343", "No association"],
        ["Chi-square", "Day code vs delay flag", "8.364", "0.137", "No significant association"],
        ["Chi-square", "Month vs delay flag", "10.340", "0.500", "No association"],
        ["Chi-square", "Traffic score vs delay flag", "77.430", "0.825", "No association; sparse categories"],
        ["Chi-square", "Weather score vs delay flag", "113.128", "0.174", "No association; sparse categories"],
        ["Chi-square", "Delay vs refund", "283.54", "1.27e-63", "Strong association"],
        ["Chi-square", "Delay vs cancellation", "0.065", "0.798", "No association"],
        ["Mann-Whitney", "Delivery time by delay flag", "Not reported", "Very small", "Delayed orders are slower by definition"],
        ["Mann-Whitney", "Customer rating by delay flag", "Not reported", "0.632", "No material difference"],
        ["Pearson", "Distance vs delivery time", "r = 0.864", "Very small", "Strong positive"],
        ["Spearman", "Distance vs delivery time", "rho = 0.871", "Very small", "Strong positive"],
    ],
    widths=[1.15, 2.1, 1.0, 1.0, 1.4], font_size=8.0, align_center=True)

doc.add_heading("Appendix D. File Audit", level=1)
add_table(doc,
    ["File", "Status", "Use in this report"],
    [
        ["Data/food_delivery_analytics_dataset.csv", "Inspected", "Raw data, missing-value audit"],
        ["Data/cleaned_food_delivery_analytics_dataset.csv", "Inspected", "Primary analysis file"],
        ["Notebooks/04_Data_Quality_Assessment.ipynb", "Inspected", "Quality findings"],
        ["Notebooks/05_Data_Cleaning_and_Preparation.ipynb", "Inspected", "Imputation and derived columns"],
        ["Notebooks/06_Python_EDA_and_Statistical_Analysis.ipynb", "Inspected", "EDA and tests"],
        ["Sql/01_Data_Validation_and_Delivery_Performance.sql", "Inspected", "Q1-Q5 query logic"],
        ["Sql/02_Time_and_City_Analysis.sql", "Inspected", "Q6-Q10 query logic"],
        ["Sql/03_Operational_and_Customer_Analysis.sql", "Inspected", "Q11-Q17 query logic"],
        ["Sql/04_Financial_and_Refund_Analysis.sql", "Inspected", "Q18-Q20 query logic"],
        ["Reports/01_Business_Understanding.md", "Inspected", "Problem framing"],
        ["Reports/02_Dataset_Discovery_and_Initial_Exploration.md", "Inspected", "Data inventory"],
        ["Reports/03_Food_Delivery_Analytics_Excel_Results_Report.pdf", "Inspected", "Excel checks"],
        ["Reports/04_SQL_Business_Analysis_Results.docx", "Inspected", "SQL reconciliation"],
        ["PowerBI/Food_Delivery_Analytics.pbix", "Inspected", "Pages, measures, calculated columns, model"],
        ["Screenshots/Delivery_Performance_Overview.jpg", "Inspected", "Dashboard page 1"],
        ["Screenshots/Operational_Performance_Analysis.jpg", "Inspected", "Dashboard page 2"],
        ["Screenshots/Customer_and_Financial_Analysis.jpg", "Inspected", "Dashboard page 3"],
        ["~$DOC.docx", "Not a document", "Word lock file, ignored"],
    ],
    widths=[3.6, 0.75, 2.3], font_size=7.2)

doc.save(os.path.join(ROOT, "Business_Insights_and_Client_Recommendations.docx"))
print("Saved business report docx")
