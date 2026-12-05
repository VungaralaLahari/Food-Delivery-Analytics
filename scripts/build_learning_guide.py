import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from docx_helpers import *
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHOT = os.path.join(ROOT, "Screenshots")

doc = setup_document(
    "Food Delivery Analytics: Complete Project Learning Guide",
    "A private end-to-end walkthrough of the business problem, data, Python, SQL, statistics and Power BI",
    "Food Delivery Analytics | Complete Project Learning Guide"
)

cover(
    doc,
    "Complete Project\nLearning Guide",
    "Food Delivery Analytics: Delivery Delays and Operational Performance",
    "A private, detailed walkthrough for revision, interviews and portfolio preparation",
    [
        "Project: Food Delivery Analytics",
        "Dataset: 15,000 orders, 30 raw columns, 32 cleaned columns",
        "Stack: Python, pandas, MySQL, Power BI, DAX",
        "Version: 1.0 | December 2026",
        "This guide is more detailed than the client-facing insights report.",
    ]
)

doc.add_heading("How to Use This Guide", level=1)
add_para(doc, "This guide is written as a learning document, not as a client deliverable. It explains what was done, why it was done, what the output means, what could go wrong, and how to talk about it in an interview. It is deliberately more detailed than the business insights report.")
add_para(doc, "Use it in four ways:", bold=True)
add_bullets(doc, [
    "**Revision:** read one chapter at a time and reproduce the code on the cleaned dataset.",
    "**Interview preparation:** use Chapter 10 for short answers and Chapter 9 for business framing.",
    "**Portfolio preparation:** use Chapter 11 as a final quality checklist before publishing.",
    "**Client preparation:** use the business report for the decision narrative and this guide for the technical backup.",
])
add_callout(doc, "The central lesson",
    "The hardest part of this project is not writing code. It is defining the metric, reconciling conflicting sources and resisting the temptation to turn a correlation into a cause. "
    "A good analyst can explain why 9.47%, 9.49%, 10.93% and 47.77% can all appear in the same project without pretending they are the same number.")

doc.add_heading("Contents", level=1)
add_toc(doc)
add_para(doc, "If the contents list does not populate automatically, right-click it and choose Update Field.", italic=True, size=9, color=GREY)

# CHAPTER 1
doc.add_heading("Chapter 1. Project Understanding", level=1)
doc.add_heading("1.1 The business problem", level=2)
add_para(doc, "A food delivery platform is receiving complaints about late deliveries. Refunds are increasing, restaurant partners are unhappy and delivery costs are rising. Management wants to know what is happening and what to do next.")
add_para(doc, "The problem statement is intentionally broad. It contains several assumptions that need to be tested:")
add_bullets(doc, [
    "That delays are increasing. The dataset has no time-series of platform performance, so 'increasing' cannot be verified from this file alone.",
    "That refunds are increasing. The dataset has a refund flag but no refund date, amount or reason, so the trend cannot be verified.",
    "That restaurant partners are unhappy. The dataset has restaurant ratings but no partner survey or partner ID.",
    "That delivery costs are rising. The dataset has delivery fees but no delivery cost.",
])
add_para(doc, "The analysis therefore reframes the problem as a set of measurable questions: how often are orders flagged late, how does that vary across operational conditions, and what is associated with refunds, cancellations and customer ratings?")

doc.add_heading("1.2 Why the project matters", level=2)
add_para(doc, "Delivery performance sits at the intersection of customer experience, operations and finance. A late order can lead to a complaint, a refund, a lower rating or a lost customer. A platform that cannot measure delay consistently cannot manage it.")
add_para(doc, "The project matters for three reasons:", bold=True)
add_bullets(doc, [
    "**Measurement:** the same dataset can produce very different delay rates depending on the flag and denominator. The project makes that visible.",
    "**Prioritisation:** distance, preparation time, traffic, weather, city tier and customer segment do not have equal evidence. The project ranks them by strength and reliability.",
    "**Decision quality:** the project separates what can be recommended now from what needs more data. That is more useful than a confident but unsupported answer.",
])

doc.add_heading("1.3 Stakeholders and what they need", level=2)
add_table(doc,
    ["Stakeholder", "What they care about", "What this project gives them"],
    [
        ["Operations leadership", "Delay rate, capacity, distance, preparation time", "A corrected delay baseline and a distance-first improvement direction"],
        ["Customer experience", "Refunds, complaints, ratings", "A refund association and a reason-capture recommendation"],
        ["Finance", "Order value, fees, discounts, refund loss", "A financial profile and a clear statement that refund loss cannot be calculated yet"],
        ["Restaurant partners", "Preparation time, order flow", "A preparation-time monitoring approach, with a caveat about missing partner IDs"],
        ["Delivery partners", "Experience, efficiency, workload", "A finding that experience is not a strong delay predictor in this dataset"],
        ["Data team", "Definitions, pipelines, dashboard quality", "A reconciliation of Python, SQL and Power BI issues"],
    ],
    widths=[1.35, 2.45, 2.85], font_size=8.2)

doc.add_heading("1.4 The business questions", level=2)
add_para(doc, "The project answers 20 SQL-style business questions, grouped into five themes:", bold=True)
add_table(doc,
    ["Theme", "Questions", "Main output"],
    [
        ["Data validation and delivery performance", "Q1-Q5", "Row count, duplicates, nulls, ranges, overall KPIs"],
        ["Time and city", "Q6-Q10", "Hour, day, month, city tier, festival/weekend"],
        ["Operational and customer", "Q11-Q17", "Distance, preparation, traffic, weather, experience, ratings, premium, promo, loyalty"],
        ["Financial and refund", "Q18-Q20", "Order value, fees, discounts, tips, refund patterns, city refund rate"],
        ["Python statistics", "Supplementary", "Correlation, chi-square, Mann-Whitney, effect interpretation"],
    ],
    widths=[1.8, 0.9, 3.95], font_size=8.2)

doc.add_heading("1.5 The workflow", level=2)
add_para(doc, "The project follows a ten-step workflow. Each step has a deliverable and a quality check.", bold=True)
add_table(doc,
    ["Step", "Activity", "Tool", "Output", "Quality check"],
    [
        ["1", "Business understanding", "Discussion and documents", "Problem statement and questions", "Are the questions answerable?"],
        ["2", "Dataset discovery", "Excel", "Column inventory and initial pivots", "Does each row represent one order?"],
        ["3", "Data quality assessment", "Python", "Missing values, duplicates, ranges", "Are the flags and types valid?"],
        ["4", "Cleaning and preparation", "Python", "Imputed data and derived columns", "Is the logic documented?"],
        ["5", "SQL analysis", "MySQL", "20 business queries", "Do the results reconcile?"],
        ["6", "Python EDA", "pandas, Matplotlib, Seaborn", "Charts and grouped tables", "Are the denominators correct?"],
        ["7", "Statistical testing", "SciPy", "Chi-square, Mann-Whitney, Spearman", "Are assumptions met?"],
        ["8", "Dashboard", "Power BI and DAX", "Three pages", "Do the measures match the definitions?"],
        ["9", "Business synthesis", "Writing", "Insights and recommendations", "Is each claim supported?"],
        ["10", "Reconciliation", "All sources", "File audit and discrepancy log", "Which source is reliable?"],
    ],
    widths=[0.45, 1.55, 1.35, 1.55, 1.75], font_size=7.8)

doc.add_heading("1.6 Tools and why each was used", level=2)
add_table(doc,
    ["Tool", "Role", "Why it was appropriate", "What it cannot do here"],
    [
        ["Excel", "Initial exploration", "Fast PivotTables for counts and simple rates", "Weak reproducibility and version control"],
        ["Python/pandas", "Cleaning and EDA", "Repeatable transforms, grouping, validation", "No built-in governance or scheduled refresh"],
        ["Matplotlib/Seaborn", "Charts", "Flexible exploratory visuals", "Not an interactive dashboard"],
        ["SciPy", "Statistical tests", "Standard chi-square, Mann-Whitney, Spearman", "Cannot fix a weak study design"],
        ["MySQL", "Business queries", "Portable SQL logic and interview practice", "The stored outputs are only as good as the import"],
        ["Power BI", "Dashboard", "Interactive presentation and DAX measures", "A single flat table limits drill-down"],
        ["DAX", "Measures and columns", "Dynamic aggregation and filter context", "Confusing names can create inconsistent metrics"],
    ],
    widths=[1.0, 1.35, 2.35, 1.95], font_size=8.0)

doc.add_heading("1.7 What makes this a good portfolio project", level=2)
add_bullets(doc, [
    "It uses a realistic business problem, not a toy classification task.",
    "It covers the full workflow from raw data to dashboard to recommendation.",
    "It includes data quality, reconciliation and limitations, which are often missing from portfolio projects.",
    "It shows statistical reasoning: not every visible difference is significant.",
    "It shows business judgement: the recommendation is sequenced and does not promise unquantified value.",
    "It has a clear learning trail: notebooks, SQL files, dashboard, reports and this guide.",
])

doc.add_heading("1.8 What this project does not prove", level=2)
add_bullets(doc, [
    "It does not prove that delays cause refunds. It shows a strong association.",
    "It does not prove that distance causes late delivery. It shows that distance is strongly associated with delivery duration.",
    "It does not prove that traffic or weather are unimportant. It shows that the available scores are weak and undocumented.",
    "It does not calculate refund loss, delivery cost, margin or ROI.",
    "It does not identify restaurants, partners, customers, cities or neighbourhoods.",
    "It does not validate the 11-minute delay threshold as the right service standard.",
])

# CHAPTER 2
doc.add_heading("Chapter 2. Dataset Understanding", level=1)
doc.add_heading("2.1 Source and provenance", level=2)
add_table(doc,
    ["Attribute", "Detail"],
    [
        ["Dataset name", "food_delivery_analytics_dataset.csv"],
        ["Source", "GitHub repository by Hemanth7l"],
        ["Repository", "https://github.com/Hemanth7l/Food-Delivery-Analytics"],
        ["Raw file", "Data/food_delivery_analytics_dataset.csv"],
        ["Cleaned file", "Data/cleaned_food_delivery_analytics_dataset.csv"],
        ["Raw shape", "15,000 rows x 30 columns"],
        ["Cleaned shape", "15,000 rows x 32 columns"],
        ["Grain", "One row per order"],
        ["Licence", "Not identified in the repository information inspected"],
        ["Currency", "Not documented in the CSV; source README uses a currency label"],
    ],
    widths=[1.6, 5.05], font_size=8.8)

doc.add_heading("2.2 Grain and uniqueness", level=2)
add_para(doc, "The first question in any dataset is: what does one row represent? Here, one row represents one order. The evidence is that `order_id` has 15,000 unique values and no duplicates. That does not mean every order is a delivered order: 2,003 rows are cancelled. It means each row is an order record, and the cancellation flag tells us the outcome.")
add_code(doc, """df.shape
# (15000, 30)

df['order_id'].nunique()
# 15000

df['order_id'].duplicated().sum()
# 0

df.duplicated().sum()
# 0""", caption="Python checks for shape, unique order IDs and duplicate rows")
add_para(doc, "**Why both checks matter.** A dataset can have no duplicate rows but still have duplicate order IDs if other columns differ. Conversely, it can have duplicate order IDs but no fully duplicated rows. Check both.")

doc.add_heading("2.3 Full data dictionary", level=2)
add_para(doc, "The table below covers all 30 raw columns and the two derived columns. Ranges are computed from the cleaned file. Where a definition is not documented, the table says so rather than guessing.")
add_table(doc,
    ["Column", "Type", "Range / values", "Meaning and role", "Notes"],
    [
        ["order_id", "object", "UUID, 15,000 unique", "Order identifier", "No customer ID"],
        ["city_tier", "int", "1, 2, 3", "City tier code", "Definitions undocumented"],
        ["customer_age", "int", "18 to 75", "Customer age", "No customer ID"],
        ["customer_loyalty_score", "float", "0.007 to 99.99", "Loyalty score", "Continuous, scale undocumented"],
        ["order_hour", "int", "0 to 23", "Order hour", "No minute or timestamp"],
        ["order_day_of_week", "int", "1 to 6", "Day code", "Only six values; mapping undocumented"],
        ["order_month", "int", "1 to 12", "Month", "No year"],
        ["delivery_distance_km", "float", "0.103 to 40.0", "Distance in km", "Strong duration correlate"],
        ["preparation_time_minutes", "int", "5 to 60", "Kitchen preparation time", "Moderate duration correlate"],
        ["delivery_time_minutes", "int", "10 to 180", "Actual delivery duration", "Outcome variable"],
        ["estimated_delivery_time", "int", "11 to 178", "Estimated duration", "Benchmark for delay"],
        ["traffic_level_score", "float", "1 to 10, 91 unique", "Traffic score", "Definition undocumented"],
        ["weather_severity_score", "float", "0 to 10, 101 unique", "Weather severity", "Definition undocumented"],
        ["restaurant_rating", "float", "2.3 to 5.0", "Restaurant rating", "Scale inferred"],
        ["delivery_partner_rating", "float", "2.7 to 5.0", "Partner rating", "150 missing"],
        ["customer_rating", "float", "1.5 to 5.0", "Customer rating", "150 missing"],
        ["order_value", "float", "100.0 to 215.61", "Basket value", "Floor at 100"],
        ["delivery_fee", "float", "0.0004 to 15.0", "Delivery fee", "Not delivery cost"],
        ["discount_amount", "float", "0.0008 to 30.0", "Discount", "Not necessarily promo cost"],
        ["tip_amount", "float", "0.0002 to 25.0", "Tip", "150 missing"],
        ["final_amount_paid", "float", "72.40 to 238.60", "Final amount", "Accounting identity"],
        ["number_of_items", "int", "1 to 12", "Item count", "Basket size"],
        ["cancellation_flag", "bool", "True / False", "Cancellation indicator", "No reason"],
        ["delayed_delivery_flag", "bool", "True / False", "Supplied delay indicator", "Threshold-like, see 2.5"],
        ["refund_flag", "bool", "True / False", "Refund indicator", "No amount or reason"],
        ["promo_code_used", "bool", "True / False", "Promo indicator", "Discount values do not differ much"],
        ["premium_customer_flag", "bool", "True / False", "Premium segment", "No customer ID"],
        ["festival_or_weekend_flag", "bool", "True / False", "Festival/weekend indicator", "Combined flag"],
        ["delivery_partner_experience_years", "int", "1 to 15", "Partner experience", "No partner ID"],
        ["delivery_efficiency_score", "float", "1.9 to 100.0", "Efficiency score", "Formula undocumented"],
        ["delivery_time_difference", "int", "-33 to 30", "Actual minus estimated", "Derived"],
        ["calculated_delay_flag", "bool", "True / False", "Difference > 0", "Derived"],
    ],
    widths=[1.45, 0.55, 1.05, 2.0, 1.6], font_size=7.3)

doc.add_heading("2.4 Data types and what they imply", level=2)
add_para(doc, "The raw file has 6 boolean columns, 13 float columns, 10 integer columns and 1 object column. The booleans are easy to use in pandas, but they are a common source of SQL import errors. The object column is the order identifier, not a category to be modelled.")
add_code(doc, """df.info()

# bool(6), float64(13), int64(10), object(1)
# memory usage: about 2.8 MB""", caption="Data type summary from Notebook 04")
add_para(doc, "**Practical implication.** In pandas, `df['delayed_delivery_flag'].sum()` works because `True` is treated as 1. In MySQL, the same logic only works if the imported column is numeric. If the CSV is imported as text, `SUM(flag = 1)` returns 0. That is exactly what happened in the SQL results document.")

doc.add_heading("2.5 The two delay flags", level=2)
add_para(doc, "This is the most important definition in the project.")
add_table(doc,
    ["Flag", "Formula", "Count", "Rate", "What it captures"],
    [
        ["delayed_delivery_flag", "Supplied in the dataset", "1,420", "9.47% of all orders", "Orders at least 11 minutes later than estimate"],
        ["calculated_delay_flag", "delivery_time_difference > 0", "7,165", "47.77% of all orders", "Any positive difference, including 1 minute"],
        ["Difference 1-10 minutes", "0 < difference <= 10", "5,745", "38.30% of all orders", "Late but not flagged"],
        ["Difference 11+ minutes", "difference >= 11", "1,420", "9.47% of all orders", "Flagged"],
        ["Difference <= 0", "difference <= 0", "7,835", "52.23% of all orders", "On time or early"],
    ],
    widths=[1.5, 1.55, 0.75, 1.2, 1.65], font_size=8.2, align_center=True)
add_para(doc, "The supplied flag is not simply 'actual > estimated'. Every flagged order has a difference of at least 11 minutes, and every unflagged order has a difference of at most 10 minutes. The flag is therefore a tolerance-based service indicator. That is a reasonable business choice, but it must be documented.")
add_code(doc, """pd.crosstab(
    df['delayed_delivery_flag'],
    df['calculated_delay_flag'],
    rownames=['Existing Delay Flag'],
    colnames=['Calculated Delay Flag']
)

# Calculated Delay Flag  False  True
# Existing Delay Flag
# False                   7835   5745
# True                       0   1420""", caption="The existing flag is a strict subset of the calculated flag")
add_para(doc, "**How to talk about it.** Say: 'The supplied flag uses an 11-minute tolerance. The calculated flag treats any positive difference as late. The 47.77% figure is an estimate-miss rate, not the headline delay rate.' Do not say: 'The dataset is wrong.' The flag may be deliberately designed for service-level reporting.")

doc.add_heading("2.6 Missing values", level=2)
add_para(doc, "There are exactly 150 missing values in each of three columns, and they affect the same rows. The missing rate is 1.00% per column.")
add_code(doc, """missing_summary = pd.DataFrame({
    "Missing_Count": df.isnull().sum(),
    "Missing_Percentage": (df.isnull().mean() * 100).round(2)
})
missing_summary[missing_summary["Missing_Count"] > 0]

#                          Missing_Count  Missing_Percentage
# delivery_partner_rating            150                 1.0
# customer_rating                    150                 1.0
# tip_amount                         150                 1.0""", caption="Missing-value summary from Notebook 04")
add_para(doc, "**Why the pattern matters.** If the same 150 rows are missing all three fields, the missingness may be structural. For example, those orders may not have been rated or tipped. The dataset does not explain it. Mean imputation is a simple choice, but it assumes the missing values are similar to the observed mean and it ignores the joint pattern.")
add_para(doc, "**Better alternatives.** A median or model-based imputation, a missing indicator, or leaving the values missing for analysis that can handle them. The current project uses mean imputation and documents the consequence.")

doc.add_heading("2.7 Data quality issues", level=2)
add_table(doc,
    ["Issue", "Evidence", "Impact", "Treatment"],
    [
        ["Six weekday codes", "Only 1-6; code 1 has 4,306 orders", "Day-of-week analysis is incomplete", "Exploratory only"],
        ["Day 1 overrepresented", "28.7% of orders", "Day comparisons may be distorted", "Report counts, not just rates"],
        ["No restaurant ID", "No column", "Cannot measure restaurant performance", "Preparation time as proxy"],
        ["No partner ID", "No column", "Cannot measure individual partner performance", "Experience and efficiency scores"],
        ["No customer ID", "No column", "Cannot measure repeat behaviour", "Order-level analysis"],
        ["No city or zone", "Only city_tier 1-3", "Location analysis is coarse", "City tier only"],
        ["No full timestamp", "Hour, day code, month only", "Cannot analyse exact dates or peaks", "Use available time fields"],
        ["No refund amount", "Only refund_flag", "Cannot calculate refund loss", "Flag analysis only"],
        ["No refund reason", "No column", "Cannot explain 71% of refunds", "Recommend reason capture"],
        ["No delivery cost", "Delivery fee is revenue, not cost", "Cannot calculate margin", "No margin claim"],
        ["Undocumented scores", "Traffic, weather, efficiency", "Hard to interpret coefficients", "Treat as contextual"],
        ["Bounded values", "Order value floor at 100; fees, discounts and tips sit below round caps", "May be synthetic or curated", "Avoid strong generalisation"],
    ],
    widths=[1.3, 1.85, 1.9, 1.6], font_size=7.8)

doc.add_heading("2.8 What the dataset can and cannot answer", level=2)
add_table(doc,
    ["Question", "Can it be answered?", "Why"],
    [
        ["How many orders are flagged delayed?", "Yes", "Flag and order count are present"],
        ["What is the delay rate by city tier?", "Yes, with caveats", "City tier is present, but definitions are undocumented"],
        ["What is the delay rate by restaurant?", "No", "No restaurant ID"],
        ["What is the delay rate by delivery partner?", "No", "No partner ID"],
        ["Is distance associated with delivery time?", "Yes", "Distance and duration are present"],
        ["Is traffic associated with delay?", "Partially", "Score exists, but definition is undocumented and association is weak"],
        ["Do delayed orders get more refunds?", "Yes, association", "Both flags are present"],
        ["How much refund loss is caused by delay?", "No", "No refund amount"],
        ["Does delay cause lower ratings?", "No causal claim", "Ratings exist, but design is observational"],
        ["Which city has the worst delay?", "No", "Only city tier, no city"],
        ["What is the profit impact?", "No", "No cost or margin data"],
    ],
    widths=[2.2, 1.4, 3.05], font_size=8.2)

doc.add_heading("2.9 Source repository differences", level=2)
add_para(doc, "The source repository README reports different headline counts from the CSV used in this project. The CSV is the authoritative file for the analysis. The differences are recorded rather than silently overwritten.")
add_table(doc,
    ["Metric", "Source README (as inspected)", "This project's CSV"],
    [
        ["Rows", "15,000", "15,000"],
        ["Columns", "30", "30 raw, 32 cleaned"],
        ["Cancelled orders", "1,925", "2,003"],
        ["Delayed orders", "1,077", "1,420"],
        ["Refunded orders", "618", "618"],
        ["Average final amount", "119.08", "119.08"],
    ],
    widths=[1.7, 2.3, 2.65], font_size=8.4)
add_para(doc, "**Why this matters.** A portfolio project should not pretend that all sources agree. The correct behaviour is to state which file was analysed, show the difference and explain that the CSV was treated as the source of truth because it is the file used by the notebooks, SQL scripts and Power BI model.")

doc.add_heading("2.10 The data dictionary exercise", level=2)
add_para(doc, "A good exercise is to write a one-line definition for every column and mark whether it is documented or inferred. The table in 2.3 is the result. Notice how many definitions are inferred:")
add_bullets(doc, [
    "City tier codes are not defined.",
    "Traffic and weather scores are not defined.",
    "The efficiency score formula is not defined.",
    "The weekday mapping is not defined.",
    "The rating scales are inferred from the range.",
    "The currency is not documented in the CSV.",
])
add_table(doc,
    ["Item", "Status", "Risk if the assumption is wrong", "How to verify"],
    [
        ["Order identity", "Documented by the data", "Low: order_id is unique", "Count distinct IDs"],
        ["Column names", "Partially documented", "Medium: names suggest meaning but not calculation", "Source data dictionary"],
        ["City tier", "Inferred from values 1-3", "High: location conclusions could be wrong", "Operations definition"],
        ["Traffic score", "Inferred from values 1-10", "High: a 10 may not mean the same in every city", "Source system and scale"],
        ["Weather score", "Inferred from values 0-10", "High: severity scale is unknown", "Source system and scale"],
        ["Efficiency score", "Inferred from values 1.9-100", "High: may be derived from delivery time", "Formula and lineage"],
        ["Weekday code", "Inferred from values 1-6", "Medium: day-of-week story is incomplete", "Calendar mapping"],
        ["Currency", "Not documented in CSV", "Medium: amounts cannot be compared to finance", "Finance confirmation"],
        ["Refund amount", "Not present", "High: refund loss cannot be calculated", "Finance data"],
        ["Refund reason", "Not present", "High: most refunds cannot be explained", "Customer service data"],
    ],
    widths=[1.35, 1.45, 2.25, 1.55], font_size=7.8)
add_para(doc, "**Interview tip.** When asked about a dataset, do not start with the model. Start with the grain, the target, the definitions and the missing data. That is what a senior analyst does.")

# CHAPTER 3
doc.add_heading("Chapter 3. Excel Initial Exploration", level=1)
doc.add_heading("3.1 The role of Excel", level=2)
add_para(doc, "Excel was used for the first pass: load the CSV, count records, build PivotTables and check whether the columns behaved as expected. The goal was not to produce the final analysis. It was to understand the data and generate hypotheses.")
add_para(doc, "The Excel workbook itself is not in the project folder. The available evidence is `Reports/03_Food_Delivery_Analytics_Excel_Results_Report.pdf`, which describes itself as a reconstructed record of the initial Excel exploration. That distinction matters: the PDF is a report about the Excel work, not the workbook.")

doc.add_heading("3.2 Overall counts", level=2)
add_table(doc,
    ["Metric", "Excel result", "Verified in CSV?", "Note"],
    [
        ["Total order IDs", "15,000", "Yes", "15,000 unique order IDs"],
        ["Delayed orders", "1,420", "Yes", "Supplied flag"],
        ["Cancelled orders", "2,003", "Yes", "Cancellation flag"],
        ["Refunded orders", "618", "Yes", "Refund flag"],
        ["Delayed and refunded", "179", "Yes", "Intersection"],
        ["Average customer rating", "3.9936", "Yes", "Mean of customer_rating"],
    ],
    widths=[1.65, 1.25, 1.25, 2.5], font_size=8.4, align_center=True)
add_para(doc, "The preliminary proportions in the PDF are also correct: delayed 9.47%, cancelled 13.35%, refunded 4.12%, delayed-and-refunded 1.19%. The PDF explicitly warns that the delayed share is not the final delay rate because the eligibility denominator is unconfirmed. That warning was correct and is one of the reasons this project treats the denominator as a first-class issue.")

doc.add_heading("3.3 City-tier PivotTable", level=2)
add_table(doc,
    ["City tier", "Orders", "Delayed", "Delay %", "Average delivery time"],
    [
        ["1", "3,723", "347", "9.32%", "94.17"],
        ["2", "3,757", "340", "9.05%", "93.72"],
        ["3", "7,520", "733", "9.75%", "94.33"],
    ],
    widths=[0.9, 0.85, 0.85, 0.85, 1.55], font_size=8.4, align_center=True)
add_para(doc, "The counts and rates are correct. The initial reading was that Tier 3 had the highest delay rate. The Python chi-square test later showed that the difference is not statistically significant (p = 0.462). This is a good example of why an initial pivot is a hypothesis, not a conclusion.")

doc.add_heading("3.4 Hourly PivotTable", level=2)
add_para(doc, "The PDF contains hourly order counts and a sequence of delayed-order counts. The order counts are correct. The PDF itself marks the delayed sequence as unverified, and it should not be used. The Python analysis computes the hourly rates directly from the cleaned file.")
add_table(doc,
    ["Hour", "Orders", "Delayed", "Delay rate"],
    [
        ["00:00", "659", "53", "8.04%"],
        ["09:00", "625", "48", "7.68%"],
        ["13:00", "630", "68", "10.79%"],
        ["21:00", "634", "71", "11.20%"],
        ["22:00", "645", "79", "12.25%"],
    ],
    widths=[0.8, 0.8, 0.8, 0.9], font_size=8.4, align_center=True)
add_para(doc, "The highest observed hourly rate is at 22:00, followed by 21:00 and 13:00. The lowest is at 09:00. The overall chi-square test across 24 hours is not significant (p = 0.343), so these are monitoring signals, not proven peak effects.")

doc.add_heading("3.5 Day-of-week PivotTable", level=2)
add_para(doc, "The Excel PDF preserved only the delayed-order counts by observed weekday category. It did not preserve the total orders per category, so it cannot support a delay rate. The counts are shown below exactly as reported, with neutral labels because the raw category values were not preserved in the Excel notes.")
add_table(doc,
    ["Observed category", "Delayed orders"],
    [
        ["1", "454"],
        ["2", "190"],
        ["3", "195"],
        ["4", "187"],
        ["5", "196"],
        ["6", "198"],
        ["Total", "1,420"],
    ],
    widths=[1.6, 1.3], font_size=8.4, align_center=True)
add_para(doc, "Python later confirmed that the raw field contains six codes, 1 to 6, and computed the full order counts and rates directly from the CSV. These are Python results, not Excel results:")
add_table(doc,
    ["Day code", "Orders", "Delayed", "Delay rate"],
    [
        ["1", "4,306", "454", "10.54%"],
        ["2", "2,132", "190", "8.91%"],
        ["3", "2,146", "195", "9.09%"],
        ["4", "2,104", "187", "8.89%"],
        ["5", "2,167", "196", "9.04%"],
        ["6", "2,145", "198", "9.23%"],
        ["Total", "15,000", "1,420", "9.47%"],
    ],
    widths=[0.9, 0.85, 0.85, 0.9], font_size=8.4, align_center=True)
add_para(doc, "Code 1 has 4,306 orders, or 28.7% of the dataset, which is much larger than the other codes. The mapping from code to weekday is undocumented. The day-of-week analysis is therefore exploratory. The chi-square p-value is 0.137, which is suggestive but not significant at the 5% level.")

doc.add_heading("3.6 Monthly PivotTable", level=2)
add_para(doc, "The PDF contains a partial monthly table for the first six months. The counts and delayed counts are correct for those months. The full 12-month pattern is computed from the CSV in Python.")
add_table(doc,
    ["Month", "Orders", "Delayed", "Delay rate"],
    [
        ["Jan", "1,289", "117", "9.08%"],
        ["Feb", "1,257", "106", "8.43%"],
        ["Mar", "1,270", "120", "9.45%"],
        ["Apr", "1,210", "114", "9.42%"],
        ["May", "1,242", "129", "10.39%"],
        ["Jun", "1,230", "113", "9.19%"],
    ],
    widths=[0.8, 0.85, 0.85, 0.9], font_size=8.4, align_center=True)
add_para(doc, "The full-year all-order rate ranges from 8.43% to 10.73%. The chi-square test across 12 months gives p = 0.500. There is no statistically significant seasonal effect in this dataset.")

doc.add_heading("3.7 Distance and preparation PivotTables", level=2)
add_para(doc, "The Excel distance PivotTable uses bins of roughly 10 km. The delayed counts are 329, 350, 360 and 381 for the four bins. The Python analysis uses both the 10-km bins and the dashboard's 0-2, 2-5, 5-10, 10-15 and 15+ bands. The direction is the same: delivery time rises strongly with distance.")
add_para(doc, "The preparation-time PivotTable shows cancellation counts of 324, 360, 369, 372, 333 and 245 across the preparation bands. These were verified. The cancellation rate does not show a simple monotonic pattern, which is why preparation time should not be treated as a simple cancellation lever.")

doc.add_heading("3.8 What Excel got right, and what needed verification", level=2)
add_table(doc,
    ["Excel output", "Status", "Lesson"],
    [
        ["Total counts", "Correct", "Counts are a good first check"],
        ["City-tier counts", "Correct", "Rates need denominators and tests"],
        ["Hourly order counts", "Correct", "Counts are not rates"],
        ["Hourly delayed sequence", "Unverified", "Do not reuse a number without checking the source"],
        ["Day-of-week counts", "Correct", "Watch for unequal category sizes"],
        ["Monthly partial table", "Correct for shown months", "A partial table is not a full trend"],
        ["Distance delayed counts", "Correct", "Binning choices change the story"],
        ["Preparation cancellation counts", "Correct", "A count is not a rate"],
        ["Traffic delayed counts", "Mostly correct", "Combined bins can hide detail"],
        ["Overall percentages", "Correct", "State the denominator"],
    ],
    widths=[1.7, 1.4, 3.55], font_size=8.2)

doc.add_heading("3.9 Excel lessons for interviews", level=2)
add_bullets(doc, [
    "A PivotTable answers a question about the rows you put in it. It does not choose the right denominator for you.",
    "Counts are useful for validation, but rates are needed for comparison.",
    "A partial table should never be presented as a complete trend.",
    "When a report says 'unverified', treat it as unverified, even if the number looks plausible.",
    "Excel is excellent for exploration and poor for reproducible, governed analysis. Use it to generate hypotheses, then move to code.",
])

# CHAPTER 4
doc.add_heading("Chapter 4. Python Data Quality Assessment", level=1)
doc.add_heading("4.1 Objective", level=2)
add_para(doc, "Notebook 04 answers a simple question: is the dataset structurally sound enough to analyse? It checks shape, types, missing values, duplicates, unique IDs, category counts and basic ranges. It does not clean or model yet.")

doc.add_heading("4.2 Imports and load", level=2)
add_code(doc, """import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('Data/food_delivery_analytics_dataset.csv')""", caption="Notebook 04, cells 2-3")
add_para(doc, "The relative path assumes the notebook is run from the project root. If the notebook is opened from a different directory, the load will fail. This is a reproducibility detail worth fixing with a project-root helper or a configuration cell.")

doc.add_heading("4.3 Shape, types and missing values", level=2)
add_code(doc, """df.shape
# (15000, 30)

df.info()
# 15000 entries, 30 columns
# bool(6), float64(13), int64(10), object(1)

df.isnull().sum()
# delivery_partner_rating    150
# customer_rating            150
# tip_amount                 150
# all other columns            0""", caption="Notebook 04, cells 6-8")
add_para(doc, "**Interpretation.** The dataset is small enough to inspect fully. The three missing columns are all rating or money fields. The order identifier is the only object column. The flags are already boolean, which is convenient in pandas but can cause SQL import problems.")

doc.add_heading("4.4 Duplicate checks", level=2)
add_code(doc, """df.duplicated().sum()
# 0

df['order_id'].nunique()
# 15000

df['order_id'].duplicated().sum()
# 0""", caption="Notebook 04, cells 9-12")
add_para(doc, "**Interpretation.** There are no fully duplicated rows and no duplicate order IDs. The grain is clean at the identifier level. This does not prove that every field is correct, only that there is one row per order ID.")

doc.add_heading("4.5 Category and range checks", level=2)
add_code(doc, """print("Min. Age:", df['customer_age'].min())
print("Max. Age:", df['customer_age'].max())
# Min. Age: 18
# Max. Age: 75

print("City Tiers:", df['city_tier'].unique())
# [2 1 3]

print("Order of Week:", df['order_day_of_week'].unique())
# [6 2 1 5 4 3]

print("Order Months:", df['order_month'].unique())
# [6 2 11 5 9 12 4 8 10 7 3 1]""", caption="Notebook 04, cells 18-21")
add_para(doc, "**Interpretation.** City tier has three categories. Month has twelve. Day of week has only six, which is the main categorical anomaly. The code does not assume that 1 means Monday. That is the correct choice, because the mapping is not documented.")

doc.add_heading("4.6 The data quality summary", level=2)
add_table(doc,
    ["Check", "Result", "Status"],
    [
        ["Rows", "15,000", "Pass"],
        ["Columns", "30", "Pass"],
        ["Unique order IDs", "15,000", "Pass"],
        ["Duplicate order IDs", "0", "Pass"],
        ["Fully duplicated rows", "0", "Pass"],
        ["Missing values", "150 in 3 columns", "Investigate"],
        ["Customer age range", "18 to 75", "Plausible"],
        ["City tiers", "1, 2, 3", "Pass, definitions missing"],
        ["Months", "1 to 12", "Pass"],
        ["Weekday codes", "1 to 6", "Investigate"],
        ["Data types", "Mostly numeric and boolean", "Pass"],
    ],
    widths=[2.0, 1.9, 2.75], font_size=8.4)
add_para(doc, "**Conclusion.** The dataset is structurally usable. The two issues that require action are the 150 missing rows and the six weekday codes. Both are carried forward to cleaning and analysis.")

doc.add_heading("4.7 Common DQA mistakes to avoid", level=2)
add_bullets(doc, [
    "Checking only `df.isnull().sum()` and not the pattern of missingness.",
    "Checking only `df.duplicated()` and not duplicate IDs.",
    "Assuming a numeric code has an obvious meaning.",
    "Treating a missing value as zero without justification.",
    "Ignoring data types until the SQL or Power BI step.",
    "Reporting a range without checking whether it is plausible for the business.",
])

# CHAPTER 5
doc.add_heading("Chapter 5. Python Cleaning and Preparation", level=1)
doc.add_heading("5.1 Objective", level=2)
add_para(doc, "Notebook 05 creates the analysis file. It handles missing values, adds two derived columns, compares the supplied and calculated delay flags, validates the financial identity and exports the cleaned CSV.")

doc.add_heading("5.2 Mean imputation", level=2)
add_code(doc, """df['delivery_partner_rating'] = df['delivery_partner_rating'].fillna(
    df['delivery_partner_rating'].mean()
)
df['customer_rating'] = df['customer_rating'].fillna(
    df['customer_rating'].mean()
)
df['tip_amount'] = df['tip_amount'].fillna(
    df['tip_amount'].mean()
)""", caption="Notebook 05, cell 4")
add_para(doc, "**Why mean imputation?** It is simple, transparent and preserves the column mean. It is defensible for a portfolio project when the missing rate is only 1% and the goal is descriptive analysis.")
add_para(doc, "**What it costs.** It reduces variance, ignores relationships between the three missing fields and creates a financial inconsistency. A more rigorous approach would use a missing indicator, median imputation, or multiple imputation, and would test sensitivity.")

doc.add_heading("5.3 Derived columns", level=2)
add_code(doc, """df['delivery_time_difference'] = (
    df['delivery_time_minutes'] - df['estimated_delivery_time']
)

df['calculated_delay_flag'] = (
    df['delivery_time_difference'] > 0
)""", caption="Notebook 05, cells 7-8")
add_para(doc, "**Definition.** `delivery_time_difference` is a duration gap in minutes. Positive means the delivery took longer than estimated. Zero means exactly on estimate. Negative means earlier than estimate.")
add_para(doc, "**Why keep both flags?** The supplied flag is the business indicator. The calculated flag is a diagnostic. Keeping both lets the analysis show that the business flag uses an 11-minute tolerance and that 5,745 orders were late by 1-10 minutes without being flagged.")

doc.add_heading("5.4 Flag comparison", level=2)
add_table(doc,
    ["Existing flag", "Calculated false", "Calculated true", "Total"],
    [
        ["False", "7,835", "5,745", "13,580"],
        ["True", "0", "1,420", "1,420"],
        ["Total", "7,835", "7,165", "15,000"],
    ],
    widths=[1.3, 1.4, 1.4, 1.1], font_size=8.6, align_center=True)
add_code(doc, """agreement = (
    df['delayed_delivery_flag'] ==
    df['calculated_delay_flag']
).mean() * 100

print(f"Flag agreement: {agreement:.2f}%")
# Flag agreement: 61.70%""", caption="Notebook 05, cell 11")
add_para(doc, "**Interpretation.** The flags agree on 61.70% of rows. The disagreement is entirely one-directional: every supplied flag is also a calculated flag, but not every calculated flag is a supplied flag. That is consistent with a threshold rule.")

doc.add_heading("5.5 Financial identity", level=2)
add_para(doc, "The expected identity is:")
add_code(doc, """Final_Amount = order_value + delivery_fee + tip_amount - discount_amount""", caption="Financial identity")
add_para(doc, "The notebook first compares with exact equality and finds 14,638 mismatches, or 2.41% agreement. That looks alarming, but the differences are tiny floating-point errors, often around 1e-8.")
add_code(doc, """mismatches = df[df['final_amount_paid'] != df['Final_Amount']]
print("Total mismatched records:", len(mismatches))
# 14638

agreement = (df['final_amount_paid'] == df['Final_Amount']).mean() * 100
print(f"Flag agreement: {agreement:.2f}%")
# 2.41%""", caption="Exact equality is the wrong test for floating-point money")
add_para(doc, "The notebook then uses `np.isclose` with an absolute tolerance of 0.0001. The mismatch count falls to 150, and agreement is 99.00%. Those 150 rows are exactly the rows with imputed tips. The imputed tip is added to the calculated amount, but the recorded `final_amount_paid` is unchanged.")
add_code(doc, """import numpy as np

df['Final_Amount'] = (
    df['order_value']
    + df['delivery_fee']
    + df['tip_amount']
    - df['discount_amount']
)

mismatches = df[
    ~np.isclose(df['final_amount_paid'], df['Final_Amount'], atol=0.0001)
]
print("Actual mismatches:", len(mismatches))
# 150

agreement = np.isclose(
    df['final_amount_paid'], df['Final_Amount'], atol=0.0001
).mean() * 100
print(f"Financial formula agreement: {agreement:.2f}%")
# 99.00%""", caption="Notebook 05, cell 15")
add_para(doc, "**Correct interpretation.** The financial identity holds for all 14,850 non-missing rows. The 150 mismatches are an artefact of imputation, not a data-entry error. The maximum difference is 12.43 amount units. If the project needed a clean financial table, it would recompute `final_amount_paid` after imputation or leave the tip missing.")

doc.add_heading("5.6 Export and documentation issue", level=2)
add_code(doc, """df = df.drop(['Final_Amount', 'Difference_in_final_amount'], axis=1)
df.to_csv('Data/cleaned_food_delivery_analytics_dataset.csv', index=False)""", caption="Notebook 05, cells 16-18")
add_para(doc, "The notebook summary says the export file is `data/processed/food_delivery_cleaned.csv`, but the actual export is `Data/cleaned_food_delivery_analytics_dataset.csv`. The actual file is the one used by the EDA notebook, SQL import and Power BI model. This is a documentation inconsistency, not a data error.")

doc.add_heading("5.7 A better cleaning plan", level=2)
add_bullets(doc, [
    "Add a `tip_missing` indicator before imputing.",
    "Use median imputation for skewed money fields, or multiple imputation.",
    "Recompute or explicitly preserve the financial identity after imputation.",
    "Write a data dictionary with definitions and units.",
    "Validate the export path in a single configuration constant.",
    "Add a small test that checks row count, column count, null count and financial identity.",
])

# CHAPTER 6
doc.add_heading("Chapter 6. SQL Business Analysis", level=1)
doc.add_heading("6.1 Setup", level=2)
add_para(doc, "The SQL folder contains four files with 20 business questions. The setup statements create a database, select it and rename the imported table to `food_delivery`.")
add_code(doc, """CREATE DATABASE food_delivery_analytics;
USE food_delivery_analytics;

ALTER TABLE cleaned_food_delivery_analytics_dataset
RENAME TO food_delivery;""", caption="Sql/01_Data_Validation_and_Delivery_Performance.sql, lines 1-9")
add_para(doc, "**Important.** The SQL results document does not match the full dataset. Every stored table sums to 11,099 rows, not 15,000. The boolean flags also appear to have been imported as text, because `SUM(delayed_delivery_flag = 1)` returns 0. The query logic is valid, but the execution environment is not.")

doc.add_heading("6.2 SQL concepts used", level=2)
add_table(doc,
    ["Concept", "What it does", "Where it appears"],
    [
        ["SELECT", "Chooses columns and expressions", "Every query"],
        ["FROM", "Chooses the table", "Every query"],
        ["WHERE", "Filters rows before grouping", "Not used heavily here; most filters are in CASE or conditional SUM"],
        ["GROUP BY", "Creates one row per category", "City, hour, day, month, distance, preparation, traffic, weather, experience, efficiency, loyalty"],
        ["ORDER BY", "Sorts the result", "Most grouped queries"],
        ["CASE", "Creates custom bands", "Distance, preparation, experience"],
        ["SUM(condition)", "Counts rows where the condition is true", "Delay, cancellation and refund rates"],
        ["COUNT(*)", "Counts rows", "Every rate denominator"],
        ["COUNT(DISTINCT ...)", "Counts unique values", "Q1 unique orders"],
        ["ROUND", "Controls decimal places", "Most rates and averages"],
        ["HAVING", "Filters after grouping", "Duplicate order ID check"],
    ],
    widths=[1.35, 2.35, 3.0], font_size=8.2)

doc.add_heading("6.3 File 1: Data validation and delivery performance (Q1-Q5)", level=2)
doc.add_heading("Q1. How many records and unique orders are in the dataset?", level=3)
add_code(doc, """SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT order_id) AS unique_orders
FROM food_delivery;""", caption="Q1")
add_para(doc, "**Expected on the full file:** 15,000 records and 15,000 unique orders. **Why it matters:** confirms the grain and checks for duplicate order IDs. The SQL results document does not show this output, so the 11,099-row problem was not caught in the document.")

doc.add_heading("Q2. Are there duplicate order IDs or NULL values?", level=3)
add_code(doc, """SELECT order_id, COUNT(*) AS duplicate_count
FROM food_delivery
GROUP BY order_id
HAVING COUNT(*) > 1;

SELECT
    SUM(order_id IS NULL) AS missing_order_ids,
    SUM(delivery_time_minutes IS NULL) AS missing_delivery_times,
    SUM(estimated_delivery_time IS NULL) AS missing_estimated_times,
    SUM(preparation_time_minutes IS NULL) AS missing_preparation_times,
    SUM(delivery_distance_km IS NULL) AS missing_distances,
    SUM(delayed_delivery_flag IS NULL) AS missing_delay_flags,
    SUM(cancellation_flag IS NULL) AS missing_cancellation_flags,
    SUM(refund_flag IS NULL) AS missing_refund_flags
FROM food_delivery;""", caption="Q2")
add_para(doc, "**Expected:** no duplicate IDs; zero nulls in the checked columns after cleaning. The raw file had 150 nulls in three columns, but the SQL table is built from the cleaned file. The query does not check the three rating/tip columns, which is a gap worth fixing.")

doc.add_heading("Q3. What are the minimum, maximum and average values?", level=3)
add_code(doc, """SELECT
    MIN(delivery_time_minutes) AS min_delivery_time,
    MAX(delivery_time_minutes) AS max_delivery_time,
    AVG(delivery_time_minutes) AS avg_delivery_time,
    MIN(preparation_time_minutes) AS min_preparation_time,
    MAX(preparation_time_minutes) AS max_preparation_time,
    AVG(preparation_time_minutes) AS avg_preparation_time,
    MIN(delivery_distance_km) AS min_distance,
    MAX(delivery_distance_km) AS max_distance,
    AVG(delivery_distance_km) AS avg_distance,
    MIN(order_value) AS min_order_value,
    MAX(order_value) AS max_order_value,
    AVG(order_value) AS avg_order_value
FROM food_delivery;""", caption="Q3")
add_para(doc, "**Expected:** delivery time 10-180, average 94.14; preparation 5-60, average 32.75; distance 0.103-40, average 20.13; order value 100-215.61, average 113.95. This query is a sanity check, not an insight.")

doc.add_heading("Q4. What are the total, delayed, cancelled and refunded counts and percentages?", level=3)
add_code(doc, """SELECT
    COUNT(*) AS total_orders,
    SUM(delayed_delivery_flag = 1) AS delayed_orders,
    ROUND(SUM(delayed_delivery_flag = 1) * 100.0 / COUNT(*), 2) AS delayed_percentage,
    SUM(cancellation_flag = 1) AS cancelled_orders,
    ROUND(SUM(cancellation_flag = 1) * 100.0 / COUNT(*), 2) AS cancellation_percentage,
    SUM(refund_flag = 1) AS refunded_orders,
    ROUND(SUM(refund_flag = 1) * 100.0 / COUNT(*), 2) AS refund_percentage
FROM food_delivery;""", caption="Q4")
add_para(doc, "**Expected:** 15,000; 1,420 delayed (9.47%); 2,003 cancelled (13.35%); 618 refunded (4.12%). **Why the SQL document fails:** if the flags are text, `flag = 1` is false for every row, so the delayed and refunded counts are 0 and the percentages are 0.00. The query is correct for numeric booleans; the import is not.")

doc.add_heading("Q5. What are the average actual, estimated and difference values?", level=3)
add_code(doc, """SELECT
    ROUND(AVG(delivery_time_minutes), 2) AS avg_actual_delivery_time,
    ROUND(AVG(estimated_delivery_time), 2) AS avg_estimated_delivery_time,
    ROUND(AVG(delivery_time_difference), 2) AS avg_delivery_time_difference
FROM food_delivery;""", caption="Q5")
add_para(doc, "**Expected:** 94.14, 94.14 and 0.00. The average difference is essentially zero, but the distribution is wide: -33 to +30. A mean of zero does not mean every delivery was on time. This is a key statistical lesson.")

doc.add_heading("6.4 File 2: Time and city analysis (Q6-Q10)", level=2)
doc.add_heading("Q6-Q7. Orders and delay rate by city tier", level=3)
add_code(doc, """SELECT
    city_tier,
    COUNT(*) AS total_orders,
    SUM(delayed_delivery_flag = 1) AS delayed_orders,
    ROUND(SUM(delayed_delivery_flag = 1) * 100.0 / COUNT(*), 2) AS delay_percentage,
    ROUND(AVG(delivery_time_minutes), 2) AS avg_delivery_time
FROM food_delivery
GROUP BY city_tier
ORDER BY delay_percentage DESC;""", caption="Q7, with Q6 as the simpler version")
add_para(doc, "**Expected:** Tier 1 9.32%, Tier 2 9.05%, Tier 3 9.75%. The difference is not statistically significant (p = 0.462). The query is correct. The SQL document shows 0.00 because of the boolean import issue.")

doc.add_heading("Q8. Orders and delay rate by hour", level=3)
add_code(doc, """SELECT
    order_hour,
    COUNT(*) AS total_orders,
    SUM(delayed_delivery_flag = 1) AS delayed_orders,
    ROUND(SUM(delayed_delivery_flag = 1) * 100.0 / COUNT(*), 2) AS delay_percentage
FROM food_delivery
GROUP BY order_hour
ORDER BY order_hour;""", caption="Q8")
add_para(doc, "**Expected:** 24 rows. The highest observed rate is 22:00 (12.25%), then 21:00 (11.20%) and 13:00 (10.79%). The lowest is 09:00 (7.68%). The chi-square test is not significant (p = 0.343).")

doc.add_heading("Q9. Delay rate by day code and month", level=3)
add_code(doc, """SELECT
    order_day_of_week,
    COUNT(*) AS total_orders,
    SUM(delayed_delivery_flag = 1) AS delayed_orders,
    ROUND(SUM(delayed_delivery_flag = 1) * 100.0 / COUNT(*), 2) AS delay_percentage
FROM food_delivery
GROUP BY order_day_of_week
ORDER BY order_day_of_week;

SELECT
    order_month,
    COUNT(*) AS total_orders,
    SUM(delayed_delivery_flag = 1) AS delayed_orders,
    ROUND(SUM(delayed_delivery_flag = 1) * 100.0 / COUNT(*), 2) AS delay_percentage
FROM food_delivery
GROUP BY order_month
ORDER BY order_month;""", caption="Q9")
add_para(doc, "**Expected:** six day rows and twelve month rows. Day 1 has 4,306 orders and a 10.54% delay rate; the other days are 8.89% to 9.23%. Month rates range from 8.43% to 10.73%. Neither test is significant (day p = 0.137; month p = 0.500).")

doc.add_heading("Q10. Festival/weekend versus other orders", level=3)
add_code(doc, """SELECT
    festival_or_weekend_flag,
    COUNT(*) AS total_orders,
    SUM(delayed_delivery_flag = 1) AS delayed_orders,
    ROUND(SUM(delayed_delivery_flag = 1) * 100.0 / COUNT(*), 2) AS delay_percentage,
    ROUND(AVG(delivery_time_minutes), 2) AS avg_delivery_time
FROM food_delivery
GROUP BY festival_or_weekend_flag
ORDER BY festival_or_weekend_flag;""", caption="Q10")
add_para(doc, "**Expected:** False 9.46%, True 9.49%. The difference is essentially zero (p = 0.985). The combined flag may hide real festival effects, but the current data does not support a festival story.")

doc.add_heading("6.5 File 3: Operational and customer analysis (Q11-Q17)", level=2)
doc.add_heading("Q11. Distance ranges", level=3)
add_code(doc, """SELECT
    CASE
        WHEN delivery_distance_km < 10 THEN '0-10 km'
        WHEN delivery_distance_km < 20 THEN '10-20 km'
        WHEN delivery_distance_km < 30 THEN '20-30 km'
        ELSE '30+ km'
    END AS distance_range,
    COUNT(*) AS total_orders,
    ROUND(AVG(delivery_time_minutes), 2) AS avg_delivery_time,
    SUM(delayed_delivery_flag = 1) AS delayed_orders,
    ROUND(SUM(delayed_delivery_flag = 1) * 100.0 / COUNT(*), 2) AS delay_percentage
FROM food_delivery
GROUP BY distance_range
ORDER BY MIN(delivery_distance_km);""", caption="Q11")
add_para(doc, "**Expected:** average delivery time rises sharply with distance. The dashboard uses finer bands (0-2, 2-5, 5-10, 10-15, 15+), which produce 46.40 to 112.95 minutes. The SQL query uses 10-km bands, so the exact averages differ, but the direction is the same.")

doc.add_heading("Q12. Preparation-time ranges", level=3)
add_code(doc, """SELECT
    CASE
        WHEN preparation_time_minutes < 15 THEN '5-14 min'
        WHEN preparation_time_minutes < 25 THEN '15-24 min'
        WHEN preparation_time_minutes < 35 THEN '25-34 min'
        WHEN preparation_time_minutes < 45 THEN '35-44 min'
        ELSE '45+ min'
    END AS preparation_time_range,
    COUNT(*) AS total_orders,
    ROUND(AVG(delivery_time_minutes), 2) AS avg_delivery_time,
    ROUND(AVG(preparation_time_minutes), 2) AS avg_preparation_time,
    SUM(delayed_delivery_flag = 1) AS delayed_orders,
    ROUND(SUM(delayed_delivery_flag = 1) * 100.0 / COUNT(*), 2) AS delay_percentage
FROM food_delivery
GROUP BY preparation_time_range
ORDER BY MIN(preparation_time_minutes);""", caption="Q12")
add_para(doc, "**Expected:** delivery time rises with preparation time, but the delay rate is fairly flat. The dashboard uses different bands (0-10, 11-20, 21-30, 31-40, 40+), which produce 9.20% to 9.90% on the corrected denominator.")

doc.add_heading("Q13. Traffic and weather", level=3)
add_code(doc, """SELECT
    ROUND(traffic_level_score, 0) AS traffic_score,
    COUNT(*) AS total_orders,
    ROUND(AVG(delivery_time_minutes), 2) AS avg_delivery_time
FROM food_delivery
GROUP BY ROUND(traffic_level_score, 0)
ORDER BY traffic_score;

SELECT
    ROUND(weather_severity_score, 0) AS weather_score,
    COUNT(*) AS total_orders,
    ROUND(AVG(delivery_time_minutes), 2) AS avg_delivery_time
FROM food_delivery
GROUP BY ROUND(weather_severity_score, 0)
ORDER BY weather_score;""", caption="Q13")
add_para(doc, "**Expected:** traffic score 1 averages 86.18 minutes; score 10 averages 103.44. Weather score 0 averages 85.50; score 10 averages 101.12. The relationship is weak and the scores are undocumented. The SQL document's tables sum to 11,099 rows, not 15,000.")

doc.add_heading("Q14. Partner experience", level=3)
add_code(doc, """SELECT
    CASE
        WHEN delivery_partner_experience_years < 1 THEN 'Below 1 year'
        WHEN delivery_partner_experience_years < 3 THEN '1-2 years'
        WHEN delivery_partner_experience_years < 5 THEN '3-4 years'
        ELSE '5+ years'
    END AS experience_group,
    COUNT(*) AS total_orders,
    ROUND(AVG(delivery_time_minutes), 2) AS avg_delivery_time,
    SUM(delayed_delivery_flag = 1) AS delayed_orders,
    ROUND(SUM(delayed_delivery_flag = 1) * 100.0 / COUNT(*), 2) AS delay_percentage
FROM food_delivery
GROUP BY experience_group
ORDER BY MIN(delivery_partner_experience_years);""", caption="Q14")
add_para(doc, "**Expected:** the minimum experience is 1 year, so the 'Below 1 year' group is empty. The dashboard uses 0-1, 1-3, 3-5, 5-8 and above 8. The corrected delay rates are 9.18% to 10.32%, with no monotonic pattern. Experience is not a strong delay predictor.")

doc.add_heading("Q15. Efficiency score", level=3)
add_code(doc, """SELECT
    ROUND(delivery_efficiency_score, 0) AS efficiency_score,
    COUNT(*) AS total_orders,
    ROUND(AVG(delivery_time_minutes), 2) AS avg_delivery_time
FROM food_delivery
GROUP BY ROUND(delivery_efficiency_score, 0)
ORDER BY efficiency_score;""", caption="Q15")
add_para(doc, "**Expected:** 97 rows because the score is rounded to integers. Average delivery time falls as the efficiency score rises. The correlation is -0.819, but the formula is undocumented. The score may be derived from delivery time, so it is not an independent cause.")

doc.add_heading("Q16. Ratings by delay status", level=3)
add_code(doc, """SELECT
    delayed_delivery_flag,
    COUNT(*) AS total_orders,
    ROUND(AVG(restaurant_rating), 2) AS avg_restaurant_rating,
    ROUND(AVG(delivery_partner_rating), 2) AS avg_partner_rating,
    ROUND(AVG(customer_rating), 2) AS avg_customer_rating
FROM food_delivery
GROUP BY delayed_delivery_flag
ORDER BY delayed_delivery_flag;""", caption="Q16")
add_para(doc, "**Expected:** restaurant 4.10 vs 4.10; partner 4.19 vs 4.19; customer 4.01 vs 3.99. The differences are tiny. The Mann-Whitney test on customer rating gives p = 0.632, so there is no material difference.")

doc.add_heading("Q17. Premium, promo and loyalty", level=3)
add_code(doc, """SELECT
    premium_customer_flag,
    COUNT(*) AS total_orders,
    SUM(delayed_delivery_flag = 1) AS delayed_orders,
    ROUND(SUM(delayed_delivery_flag = 1) * 100.0 / COUNT(*), 2) AS delay_percentage
FROM food_delivery
GROUP BY premium_customer_flag;

SELECT
    promo_code_used,
    COUNT(*) AS total_orders,
    SUM(delayed_delivery_flag = 1) AS delayed_orders,
    ROUND(SUM(delayed_delivery_flag = 1) * 100.0 / COUNT(*), 2) AS delay_percentage
FROM food_delivery
GROUP BY promo_code_used;

SELECT
    ROUND(customer_loyalty_score, 0) AS loyalty_score,
    COUNT(*) AS total_orders,
    SUM(delayed_delivery_flag = 1) AS delayed_orders,
    ROUND(SUM(delayed_delivery_flag = 1) * 100.0 / COUNT(*), 2) AS delay_percentage
FROM food_delivery
GROUP BY ROUND(customer_loyalty_score, 0)
ORDER BY loyalty_score;""", caption="Q17")
add_para(doc, "**Expected:** premium 9.88% vs non-premium 9.31%; promo 9.33% vs no promo 9.57%. Neither difference is significant (p = 0.294 and p = 0.637). The loyalty query creates 101 rows; the SQL document shows 0.00 delay rates because of the boolean issue.")

doc.add_heading("6.6 File 4: Financial and refund analysis (Q18-Q20)", level=2)
doc.add_heading("Q18. Average order value, fees, discounts and tips", level=3)
add_code(doc, """SELECT
    ROUND(AVG(order_value), 2) AS avg_order_value,
    ROUND(SUM(delivery_fee), 2) AS total_delivery_fees,
    ROUND(AVG(delivery_fee), 2) AS avg_delivery_fee,
    ROUND(SUM(discount_amount), 2) AS total_discounts,
    ROUND(AVG(discount_amount), 2) AS avg_discount,
    ROUND(SUM(tip_amount), 2) AS total_tips,
    ROUND(AVG(tip_amount), 2) AS avg_tip
FROM food_delivery;""", caption="Q18")
add_para(doc, "**Expected:** average order value 113.95; total fees 112,402.96; average fee 7.49; total discounts 223,988.72; average discount 14.93; total tips 188,546.09; average tip 12.57. These are amounts, not profit.")

doc.add_heading("Q19. Order value and final amount by delay status", level=3)
add_code(doc, """SELECT
    delayed_delivery_flag,
    COUNT(*) AS total_orders,
    ROUND(AVG(order_value), 2) AS avg_order_value,
    ROUND(AVG(final_amount_paid), 2) AS avg_final_amount_paid
FROM food_delivery
GROUP BY delayed_delivery_flag
ORDER BY delayed_delivery_flag;""", caption="Q19")
add_para(doc, "**Expected:** delayed 113.60 order value and 118.39 final amount; non-delayed 113.99 and 119.16. The differences are small. There is no evidence that delayed orders are more valuable.")

doc.add_heading("Q20. Refund and cancellation patterns", level=3)
add_code(doc, """SELECT
    delayed_delivery_flag,
    cancellation_flag,
    refund_flag,
    COUNT(*) AS total_orders
FROM food_delivery
GROUP BY delayed_delivery_flag, cancellation_flag, refund_flag
ORDER BY delayed_delivery_flag, cancellation_flag, refund_flag;

SELECT
    city_tier,
    COUNT(*) AS total_orders,
    SUM(refund_flag = 1) AS refunded_orders,
    ROUND(SUM(refund_flag = 1) * 100.0 / COUNT(*), 2) AS refund_percentage
FROM food_delivery
GROUP BY city_tier
ORDER BY city_tier;""", caption="Q20")
add_para(doc, "**Expected flag combinations on the full file:** 11,380 none; 383 refund only; 1,761 cancel only; 56 cancel and refund; 1,077 delay only; 157 delay and refund; 164 delay and cancel; 22 all three. The delayed-refunded total is 179; cancelled-refunded is 78. The SQL document's combinations sum to 11,099, not 15,000.")

doc.add_heading("6.7 The SQL reconciliation problem", level=2)
add_para(doc, "The stored SQL outputs are not reliable for final rates. The evidence is consistent across every table:")
add_table(doc,
    ["Stored table", "Rows / sum", "Expected full file", "Problem"],
    [
        ["Monthly counts", "11,099", "15,000", "Incomplete import"],
        ["Traffic counts", "11,099", "15,000", "Incomplete import"],
        ["Weather counts", "11,099", "15,000", "Incomplete import"],
        ["Efficiency counts", "11,099", "15,000", "Incomplete import"],
        ["Loyalty counts", "11,099", "15,000", "Incomplete import"],
        ["Flag combinations", "11,099", "15,000", "Incomplete import"],
        ["Delay percentage columns", "0.00", "9.47%", "Flags imported as text"],
        ["Refund percentage columns", "0.00", "4.12%", "Flags imported as text"],
    ],
    widths=[1.7, 1.15, 1.3, 2.5], font_size=8.2, align_center=True)
add_para(doc, "**How to fix it.** Re-import the full cleaned CSV. Confirm `SELECT COUNT(*)` returns 15,000. Cast the flags explicitly:")
add_code(doc, """-- Example: safe conversion for text-imported flags
CASE
    WHEN LOWER(TRIM(delayed_delivery_flag)) IN ('true', '1') THEN 1
    ELSE 0
END AS delayed_flag_numeric""", caption="A defensive conversion for text-typed booleans")
add_para(doc, "Then rerun Q1-Q20 and reconcile the headline numbers to Python. Do not publish the current SQL results document as an authoritative source.")

doc.add_heading("6.8 SQL interview questions", level=2)
add_para(doc, "**Why use `COUNT(*)` instead of `COUNT(column)`?** `COUNT(*)` counts rows. `COUNT(column)` ignores nulls. For a denominator, `COUNT(*)` is usually correct unless you explicitly want non-null values.")
add_para(doc, "**Why use `SUM(flag = 1)`?** In MySQL, a boolean expression returns 1 or 0, so summing it counts true rows. It only works if the column is numeric. If it is text, the comparison fails.")
add_para(doc, "**Why use `COUNT(DISTINCT order_id)`?** To avoid double-counting if the table has duplicate order rows. It is a validation measure, not a replacement for a clean grain.")
add_para(doc, "**What is the difference between WHERE and HAVING?** `WHERE` filters rows before grouping. `HAVING` filters groups after aggregation. The duplicate check uses `HAVING COUNT(*) > 1`.")
add_para(doc, "**Why does `ORDER BY MIN(delivery_distance_km)` work with a CASE group?** It sorts the grouped result by the smallest distance in each group, which preserves the intended band order. It is a useful trick when the group label is text.")

# CHAPTER 7
doc.add_heading("Chapter 7. Python EDA and Statistical Analysis", level=1)
doc.add_heading("7.1 Load and split columns", level=2)
add_code(doc, """df = pd.read_csv('Data/cleaned_food_delivery_analytics_dataset.csv')

numerical_columns = df.select_dtypes(include=['int64', 'float64']).columns
categorical_columns = df.select_dtypes(include=['object', 'bool']).columns""", caption="Notebook 06, cells 2-5")
add_para(doc, "The split is a convenience, not a perfect type model. `city_tier`, `order_hour` and `order_month` are numeric but categorical in meaning. `order_id` is categorical but has 15,000 unique values, so it should not be plotted as a category.")

doc.add_heading("7.2 Univariate analysis and outliers", level=2)
add_para(doc, "The notebook creates histograms and boxplots for all numerical columns. It then uses the IQR rule to count potential outliers:")
add_table(doc,
    ["Column", "Potential outliers", "Decision"],
    [
        ["restaurant_rating", "55", "Retain"],
        ["delivery_partner_rating", "13", "Retain"],
        ["customer_rating", "23", "Retain"],
        ["order_value", "921", "Retain"],
        ["final_amount_paid", "680", "Retain"],
        ["delivery_time_difference", "175", "Retain"],
    ],
    widths=[2.0, 1.3, 1.2], font_size=8.4, align_center=True)
add_para(doc, "**Why retain?** The extreme values are plausible: low ratings, high-value orders and unusually early or late deliveries. Removing them would distort the business reality. The correct treatment is to understand them, not delete them.")
add_para(doc, "**Interview point.** The IQR rule flags values that are unusual relative to the distribution. It does not decide whether they are errors. A senior analyst investigates before removing.")

doc.add_heading("7.3 Overall KPIs", level=2)
add_code(doc, """total_orders = len(df)
delayed_orders = df['delayed_delivery_flag'].sum()
cancelled_orders = df['cancellation_flag'].sum()
refunded_orders = df['refund_flag'].sum()

delay_percentage = delayed_orders / total_orders * 100
cancellation_percentage = cancelled_orders / total_orders * 100
refund_percentage = refunded_orders / total_orders * 100""", caption="Notebook 06, cell 16")
add_table(doc,
    ["KPI", "Count", "Rate", "Note"],
    [
        ["Total orders", "15,000", "100%", "One row per order"],
        ["Delayed", "1,420", "9.47%", "Supplied flag"],
        ["Cancelled", "2,003", "13.35%", "No reason"],
        ["Refunded", "618", "4.12%", "No amount or reason"],
        ["Average delivery time", "-", "94.14 min", "Mean"],
        ["Average estimate", "-", "94.14 min", "Mean"],
        ["Average difference", "-", "-0.0014 min", "Essentially zero"],
        ["Average customer rating", "-", "3.99", "Inferred 5-point scale"],
    ],
    widths=[1.65, 1.0, 1.1, 2.9], font_size=8.4, align_center=True)

doc.add_heading("7.4 Time-based analysis", level=2)
add_para(doc, "The notebook groups by hour, day code, month and festival/weekend. The charts use `delayed_delivery_flag.mean() * 100`, which is the all-order rate. This is consistent with the 9.47% headline.")
add_table(doc,
    ["Dimension", "Lowest", "Highest", "Test", "Conclusion"],
    [
        ["Hour", "09:00: 7.68%", "22:00: 12.25%", "p = 0.343", "Not significant"],
        ["Day code", "Code 4: 8.89%", "Code 1: 10.54%", "p = 0.137", "Suggestive, not significant"],
        ["Month", "Feb: 8.43%", "Aug: 10.73%", "p = 0.500", "Not significant"],
        ["Festival/weekend", "False: 9.46%", "True: 9.49%", "p = 0.985", "No effect"],
    ],
    widths=[1.15, 1.35, 1.35, 0.9, 1.65], font_size=8.2, align_center=True)
add_para(doc, "**How to phrase it.** 'The observed delay rate is highest at 22:00 and lowest at 09:00, but the overall hourly test is not significant. I would treat the peak as a monitoring signal and test a small capacity pilot rather than claim a proven peak effect.'")

doc.add_heading("7.5 Location analysis", level=2)
add_para(doc, "City tier is the only location field. The all-order rates are 9.32%, 9.05% and 9.75%. The chi-square p-value is 0.462, so there is no statistically significant difference. Tier 3 has the most orders (7,520), so it contributes the most absolute delayed orders, but not a materially higher rate.")
add_para(doc, "**Important.** The dashboard's city chart uses a different measure and shows 10.78%, 10.46% and 11.23%. The corrected non-cancelled rates are 9.42%, 9.20% and 9.68%. The ranking is not stable across definitions. This is a good example of why a chart can be technically correct and still misleading.")

doc.add_heading("7.6 Operational analysis", level=2)
add_table(doc,
    ["Variable", "Pearson with delivery time", "Spearman", "Simple R-squared", "Delay-status test"],
    [
        ["Distance", "0.864", "0.871", "74.6%", "Not tested directly; duration outcome"],
        ["Preparation time", "0.394", "Not reported", "15.5%", "Weak/flat"],
        ["Traffic score", "0.163", "0.152", "2.7%", "p = 0.825 raw; sparse"],
        ["Weather score", "0.136", "0.129", "1.9%", "p = 0.174 raw; sparse"],
        ["Efficiency score", "-0.819", "Not reported", "67.1%", "Definition undocumented"],
        ["Experience", "0.003", "Not reported", "0.0%", "Weak/flat"],
    ],
    widths=[1.35, 1.55, 0.85, 1.05, 1.4], font_size=8.0, align_center=True)
add_para(doc, "**Distance.** The strongest correlate. Average delivery time rises from 46.40 minutes at 0-2 km to 112.95 minutes above 15 km. The delay rate rises only from 6.03% to 9.76%, because the estimate also rises with distance.")
add_para(doc, "**Preparation time.** Moderate duration correlate, weak delay correlate. The corrected delay rate across preparation bands is 9.20%, 9.47%, 8.82%, 9.53% and 9.90%. The relationship is not monotonic.")
add_para(doc, "**Traffic and weather.** Weak. The average delivery time rises, but the delay rate is not consistently higher. The score definitions are undocumented.")
add_para(doc, "**Efficiency.** Strong negative correlation, but likely mechanical. Do not treat it as a cause without the formula.")

doc.add_heading("7.7 Restaurant and partner ratings", level=2)
add_table(doc,
    ["Rating", "Delayed mean", "Non-delayed mean", "Reading"],
    [
        ["Restaurant rating", "4.10", "4.10", "No material difference"],
        ["Delivery partner rating", "4.19", "4.19", "No material difference"],
        ["Customer rating", "4.01", "3.99", "No material difference"],
    ],
    widths=[1.6, 1.2, 1.3, 2.2], font_size=8.4, align_center=True)
add_para(doc, "The dataset has no restaurant or partner IDs, so these averages cannot be used to identify a good or bad partner. They describe the orders, not the partners.")

doc.add_heading("7.8 Customer and financial analysis", level=2)
add_table(doc,
    ["Segment", "Delay rate", "Average order value", "Reading"],
    [
        ["Premium", "9.88%", "123.63", "Higher value, slightly higher delay"],
        ["Non-premium", "9.31%", "110.16", "Lower value, slightly lower delay"],
        ["Promo", "9.33%", "113.86", "No delay penalty"],
        ["No promo", "9.57%", "114.02", "No delay penalty"],
        ["Delayed", "100% by definition", "113.60", "No basket premium"],
        ["Non-delayed", "0% by definition", "113.99", "No basket penalty"],
    ],
    widths=[1.2, 1.2, 1.35, 2.55], font_size=8.2, align_center=True)
add_para(doc, "**Premium.** The difference is not significant (p = 0.294). Premium customers do spend more, so service recovery may matter economically, but the delay rate itself is not materially different.")
add_para(doc, "**Promo.** The difference is not significant (p = 0.637). The average discount is almost identical with and without promo, which suggests the promo flag may not capture the actual discount mechanism. Verify the definition.")
add_para(doc, "**Financial.** Delayed and non-delayed orders have similar order values, final amounts and tips. The financial story is not basket size. It is refunds and unknown costs.")

doc.add_heading("7.9 Delay, cancellation and refund crosstabs", level=2)
add_table(doc,
    ["Delayed", "Cancelled", "Refunded", "Orders"],
    [
        ["False", "False", "False", "11,380"],
        ["False", "False", "True", "383"],
        ["False", "True", "False", "1,761"],
        ["False", "True", "True", "56"],
        ["True", "False", "False", "1,077"],
        ["True", "False", "True", "157"],
        ["True", "True", "False", "164"],
        ["True", "True", "True", "22"],
    ],
    widths=[0.9, 0.95, 0.95, 0.9], font_size=8.4, align_center=True)
add_para(doc, "**Key totals.** Delayed and refunded: 179. Cancelled and refunded: 78. Delayed and cancelled: 186. All three: 22. The delayed-refunded association is strong; the delayed-cancellation association is not.")
add_table(doc,
    ["Comparison", "Rate", "p-value", "Reading"],
    [
        ["Refund rate, delayed", "12.61%", "1.27e-63", "Strong association"],
        ["Refund rate, non-delayed", "3.23%", "1.27e-63", "Reference"],
        ["Cancellation rate, delayed", "13.10%", "0.798", "No association"],
        ["Cancellation rate, non-delayed", "13.38%", "0.798", "Reference"],
        ["Refund rate, cancelled", "3.89%", "0.627", "No association"],
        ["Refund rate, non-cancelled", "4.15%", "0.627", "Reference"],
    ],
    widths=[2.2, 0.9, 1.0, 1.8], font_size=8.2, align_center=True)

doc.add_heading("7.10 Correlation analysis", level=2)
add_para(doc, "The correlation matrix includes delivery time, estimate, difference, distance, preparation, traffic, weather, experience, efficiency and customer rating. The strongest correlations with delivery time are:")
add_table(doc,
    ["Variable", "Pearson r", "Direction", "Interpretation"],
    [
        ["Estimated delivery time", "0.971", "Positive", "The estimate is built from the same journey"],
        ["Distance", "0.864", "Positive", "Strong duration driver"],
        ["Efficiency score", "-0.819", "Negative", "Likely derived from time"],
        ["Preparation time", "0.394", "Positive", "Moderate"],
        ["Delivery time difference", "0.255", "Positive", "By construction"],
        ["Traffic", "0.163", "Positive", "Weak"],
        ["Weather", "0.136", "Positive", "Weak"],
        ["Customer rating", "0.007", "None", "No linear relationship"],
        ["Experience", "0.003", "None", "No linear relationship"],
    ],
    widths=[1.8, 0.9, 0.85, 2.2], font_size=8.2, align_center=True)
add_para(doc, "**Why Spearman?** Pearson measures linear association. Spearman measures monotonic association using ranks. For distance and delivery time, both are strong (0.864 and 0.871), so the conclusion is not sensitive to the method.")
add_para(doc, "**Why correlation is not enough.** A correlation of 0.864 does not prove that increasing distance causes delay. It shows that distance and duration move together. The business action is still distance-aware planning, but the causal claim requires a controlled design.")

doc.add_heading("7.11 Hypothesis tests", level=2)
add_table(doc,
    ["Test", "Question", "Statistic", "p-value", "Decision"],
    [
        ["Mann-Whitney", "Delivery time differs by delay flag", "12,472,701", "2.78e-74", "Reject null"],
        ["Chi-square", "City tier and delay are independent", "1.546", "0.462", "Fail to reject"],
        ["Chi-square", "Traffic score and delay are independent", "77.430", "0.825", "Fail to reject"],
        ["Chi-square", "Weather score and delay are independent", "113.128", "0.174", "Fail to reject"],
        ["Mann-Whitney", "Customer rating differs by delay flag", "9,716,065", "0.632", "Fail to reject"],
        ["Spearman", "Distance and delivery time are independent", "0.871", "~0", "Reject null"],
    ],
    widths=[1.1, 2.25, 1.0, 0.9, 1.1], font_size=8.0, align_center=True)
add_para(doc, "**Why the delivery-time test is not a business insight.** Delayed orders are defined using delivery time, so of course they are slower. The test is a sanity check, not evidence of a new finding.")
add_para(doc, "**Why the traffic test is tricky.** The raw chi-square uses 91 traffic categories, many with sparse counts. The expected-frequency assumption is violated. The result should be treated as a rough check, not a definitive test. The correlation is the more stable summary. This is a good example of checking assumptions before interpreting a p-value.")
add_para(doc, "**Why the rating test matters.** A non-significant result does not prove that customers are indifferent. It means the data does not show a difference. The rating collection process is undocumented, so the result should be reported with caution.")

doc.add_heading("7.12 p-values, effect size and multiple testing", level=2)
add_bullets(doc, [
    "A p-value is the probability of seeing a result at least as extreme if the null hypothesis were true. It is not the probability that the null is true.",
    "A small p-value does not mean the effect is large. With 15,000 rows, small differences can be statistically significant.",
    "A large p-value does not prove no effect. It means the data is consistent with no effect at the chosen threshold.",
    "The project runs many tests. A single p-value near 0.05 should not be over-interpreted. The refund result is far below any reasonable threshold; the time patterns are not.",
    "Report effect sizes and confidence intervals where possible, not just p-values.",
])

doc.add_heading("7.13 Key findings in one page", level=2)
add_bullets(doc, [
    "15,000 orders; 1,420 delayed (9.47%); 2,003 cancelled (13.35%); 618 refunded (4.12%).",
    "The supplied delay flag uses an 11-minute tolerance; 47.77% of orders missed the estimate by any amount.",
    "Distance is the strongest correlate of delivery time (r = 0.864); delay rate is much flatter across distance.",
    "Preparation time is a moderate duration correlate (r = 0.394) but a weak delay correlate.",
    "Traffic and weather are weak (r = 0.163 and 0.136) and their definitions are undocumented.",
    "City tier, festival, premium and promo differences are not statistically significant.",
    "Refunds are strongly associated with the supplied delay flag (12.61% vs 3.23%; OR 4.32).",
    "71% of refunds are not linked to a flagged delay; refund amounts and reasons are missing.",
    "Customer ratings and cancellations do not move materially with the supplied delay flag.",
    "The dashboard and SQL outputs have reconciliation issues that must be fixed before performance management.",
])

# CHAPTER 8
doc.add_heading("Chapter 8. Power BI and DAX", level=1)
doc.add_heading("8.1 Model overview", level=2)
add_para(doc, "The Power BI file contains one table, `cleaned_food_delivery_analytics_dataset`, with 15,000 rows. The model has no relationships because there is only one table. The table has 39 columns in the model: the 32 cleaned columns plus 7 calculated columns. There are 15 measures.")
add_table(doc,
    ["Model element", "Count", "Notes"],
    [
        ["Tables", "1", "Single flat table"],
        ["Relationships", "0", "No related tables"],
        ["Rows", "15,000", "Matches cleaned CSV"],
        ["Columns", "39", "32 cleaned + 7 calculated"],
        ["Measures", "15", "Some unused by visuals"],
        ["Calculated columns", "7", "Status, bands, sort keys, segment"],
        ["Report pages", "3", "Delivery, Operational, Customer and Finance"],
        ["Slicers", "0", "Page navigator only"],
    ],
    widths=[1.65, 0.8, 3.2], font_size=8.4, align_center=True)

doc.add_heading("8.2 Power Query source", level=2)
add_para(doc, "The table is loaded from a hard-coded local path:")
add_code(doc, """let
    Source = Csv.Document(
        File.Contents("C:\\Users\\shara\\Desktop\\LAHARI\\2025\\Resume Projects\\Food_Delivery\\Data\\cleaned_food_delivery_analytics_dataset.csv"),
        [Delimiter=",", Columns=32, Encoding=1252, QuoteStyle=QuoteStyle.None]
    ),
    #"Promoted Headers" = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    #"Changed Type" = ...
in
    #"Changed Type\"""", caption="Power Query source, simplified")
add_para(doc, "**Problem.** The path is machine-specific. If the file moves or the report is refreshed on another machine, the refresh fails. **Fix.** Use a parameter for the folder path, or a SharePoint/OneDrive/Google Drive connector, or a database source. Document the refresh credentials and gateway.")

doc.add_heading("8.3 Calculated columns", level=2)
add_para(doc, "Calculated columns are evaluated row by row and stored in the model. They are useful for grouping and sorting. They are not the same as measures.")
add_table(doc,
    ["Column", "Formula summary", "Purpose", "Used in"],
    [
        ["Order Status Category", "SWITCH: Cancelled, Delayed, Refunded, Remaining", "Mutually exclusive status", "Donut"],
        ["Distance Range", "<=2, <=5, <=10, <=15, above 15", "Distance bands", "Distance chart"],
        ["Preparation Time Range", "<=10, <=20, <=30, <=40, above 40", "Preparation bands", "Preparation chart"],
        ["Preparation Sort", "Map bands to 1-5", "Correct sort order", "Preparation chart"],
        ["Experience Group", "<=1, <=3, <=5, <=8, above 8", "Experience bands", "Experience chart"],
        ["Experience Sort", "Map groups to 1-5", "Correct sort order", "Experience chart"],
        ["Customer Segment", "Premium or Non-Premium", "Segment grouping", "Segment pie"],
    ],
    widths=[1.5, 2.0, 1.65, 1.5], font_size=8.0)

doc.add_heading("8.3.1 Order Status Category", level=3)
add_code(doc, """SWITCH(
    TRUE(),
    cleaned_food_delivery_analytics_dataset[cancellation_flag] = TRUE(), "Cancelled",
    cleaned_food_delivery_analytics_dataset[delayed_delivery_flag] = TRUE(), "Delayed",
    cleaned_food_delivery_analytics_dataset[refund_flag] = TRUE(), "Refunded",
    "Remaining Orders"
)""", caption="Exact calculated column")
add_para(doc, "**Why the order matters.** SWITCH stops at the first true condition. A cancelled order that is also delayed is counted as Cancelled. A delayed order that is also refunded is counted as Delayed. That makes the categories mutually exclusive, which is why the donut sums to 15,000. The delayed slice is 1,234, not 1,420, and the refunded slice is 383, not 618.")

doc.add_heading("8.3.2 Distance Range", level=3)
add_code(doc, """SWITCH(
    TRUE(),
    cleaned_food_delivery_analytics_dataset[delivery_distance_km] <= 2, "0-2 km",
    cleaned_food_delivery_analytics_dataset[delivery_distance_km] <= 5, "2-5 km",
    cleaned_food_delivery_analytics_dataset[delivery_distance_km] <= 10, "5-10 km",
    cleaned_food_delivery_analytics_dataset[delivery_distance_km] <= 15, "10-15 km",
    "Above 15 km"
)""", caption="Exact calculated column, with hyphens in the labels")
add_para(doc, "The dashboard's distance chart uses these bands. The average delivery times are 46.40, 51.95, 62.76, 74.54 and 112.95 minutes. The bands are not equal-width; the above-15 band contains 9,408 orders, or 62.7% of the dataset. That is why the average is dominated by long deliveries.")

doc.add_heading("8.3.3 Preparation Time Range and Sort", level=3)
add_code(doc, """SWITCH(
    TRUE(),
    cleaned_food_delivery_analytics_dataset[preparation_time_minutes] <= 10, "0-10 min",
    cleaned_food_delivery_analytics_dataset[preparation_time_minutes] <= 20, "11-20 min",
    cleaned_food_delivery_analytics_dataset[preparation_time_minutes] <= 30, "21-30 min",
    cleaned_food_delivery_analytics_dataset[preparation_time_minutes] <= 40, "31-40 min",
    "Above 40 min"
)

SWITCH(
    cleaned_food_delivery_analytics_dataset[Preparation Time Range],
    "0-10 min", 1,
    "11-20 min", 2,
    "21-30 min", 3,
    "31-40 min", 4,
    "Above 40 min", 5
)""", caption="Exact calculated columns")
add_para(doc, "The sort column is necessary because Power BI would otherwise sort the text labels alphabetically. The correct order is by duration, not by label.")

doc.add_heading("8.3.4 Experience Group and Sort", level=3)
add_code(doc, """SWITCH(
    TRUE(),
    cleaned_food_delivery_analytics_dataset[delivery_partner_experience_years] <= 1, "0-1 Years",
    cleaned_food_delivery_analytics_dataset[delivery_partner_experience_years] <= 3, "1-3 Years",
    cleaned_food_delivery_analytics_dataset[delivery_partner_experience_years] <= 5, "3-5 Years",
    cleaned_food_delivery_analytics_dataset[delivery_partner_experience_years] <= 8, "5-8 Years",
    "Above 8 Years"
)""", caption="Exact calculated column")
add_para(doc, "The 0-1 group contains only partners with exactly 1 year, because the minimum is 1. The group sizes are 975, 1,928, 2,000, 2,986 and 7,111. The corrected delay rates are 10.16%, 9.18%, 10.32%, 9.51% and 9.25%. There is no monotonic experience effect.")

doc.add_heading("8.3.5 Customer Segment", level=3)
add_code(doc, """IF(
    cleaned_food_delivery_analytics_dataset[premium_customer_flag] = TRUE(),
    "Premium",
    "Non-Premium"
)""", caption="Exact calculated column")
add_para(doc, "The segment pie uses this column. The dashboard shows 11.33% and 10.76% because it uses the mixed `Delay_Percentage` measure. The corrected non-cancelled rates are 10.03% and 9.28%. The difference is not statistically significant (p = 0.294).")

doc.add_heading("8.4 Measures", level=2)
add_para(doc, "Measures are evaluated at query time in the current filter context. They are the right tool for rates, averages and dynamic KPIs. The model contains 15 measures. The table below gives the exact formula and the business meaning.")

doc.add_heading("8.4.1 Delay_rate", level=3)
add_code(doc, """DIVIDE(
    CALCULATE(
        COUNTROWS(cleaned_food_delivery_analytics_dataset),
        cleaned_food_delivery_analytics_dataset[delayed_delivery_flag] = TRUE()
    ),
    cOUNTROWS(cleaned_food_delivery_analytics_dataset),
    0
)""", caption="Exact measure. Note the typo cOUNTROWS; DAX is case-insensitive, so it works.")
add_para(doc, "**What it does.** Counts rows where the delay flag is true, divides by all rows, and returns 0 if the denominator is blank. **Value:** 1,420 / 15,000 = 0.0947. **Formatting:** the card displays 0.09 because the measure is not multiplied by 100. **Problem:** it is inconsistent with `Cancellation_Rate` and `refund_rate`, which multiply by 100. **Fix:** either multiply this measure by 100 and format as a percentage, or keep it as a ratio and format the card as a percentage. Do not leave a raw decimal next to 13.35 and 4.12.")

doc.add_heading("8.4.2 Cancellation_Rate", level=3)
add_code(doc, """DIVIDE(
    CALCULATE(
        COUNTROWS(cleaned_food_delivery_analytics_dataset),
        cleaned_food_delivery_analytics_dataset[cancellation_flag] = TRUE()
    ),
    COUNTROWS(cleaned_food_delivery_analytics_dataset),
    0
) * 100""", caption="Exact measure")
add_para(doc, "**Value:** 2,003 / 15,000 * 100 = 13.35. **Formatting:** number with two decimals, no percent sign, because the measure already multiplies by 100. This is a common source of confusion. A measure should either return a ratio and be formatted as a percentage, or return a percentage number and be labelled as such. Pick one convention.")

doc.add_heading("8.4.3 refund_rate", level=3)
add_code(doc, """DIVIDE(
    CALCULATE(
        countROWS(cleaned_food_delivery_analytics_dataset),
        cleaned_food_delivery_analytics_dataset[refund_flag] = TRUE()
    ),
    COUNTROWS(cleaned_food_delivery_analytics_dataset),
    0
) * 100""", caption="Exact measure")
add_para(doc, "**Value:** 618 / 15,000 * 100 = 4.12. Same formatting convention as `Cancellation_Rate`.")

doc.add_heading("8.4.4 Delay Percentage", level=3)
add_code(doc, """DIVIDE(
    CALCULATE(
        DISTINCTCOUNT(cleaned_food_delivery_analytics_dataset[order_id]),
        cleaned_food_delivery_analytics_dataset[delayed_delivery_flag] = TRUE()
    ),
    CALCULATE(
        DISTINCTCOUNT(cleaned_food_delivery_analytics_dataset[order_id]),
        cleaned_food_delivery_analytics_dataset[cancellation_flag] = FALSE()
    ),
    0
)""", caption="Exact measure")
add_para(doc, "**Value:** 1,420 / 12,997 = 10.93%. **Problem:** the numerator includes delayed orders that were also cancelled, while the denominator excludes cancellations. This is a mixed population. It is not the same as the KPI card, and it is not a valid eligible-order delay rate. **Use:** the city and month charts. **Fix:** use a measure that filters both numerator and denominator to non-cancelled orders, or relabel the chart as a different metric.")

doc.add_heading("8.4.5 Order Count", level=3)
add_code(doc, """DISTINCTCOUNT(cleaned_food_delivery_analytics_dataset[order_id])""", caption="Exact measure")
add_para(doc, "Counts unique orders in the current filter context. Used by the status donut. Because the table has one row per order, it equals the row count, but the distinct count is safer if the grain changes.")

doc.add_heading("8.4.6 Delayed Orders", level=3)
add_code(doc, """CALCULATE(
    DISTINCTCOUNT(cleaned_food_delivery_analytics_dataset[order_id]),
    cleaned_food_delivery_analytics_dataset[delayed_delivery_flag] = TRUE()
)""", caption="Exact measure")
add_para(doc, "Counts unique delayed orders. It includes cancelled orders. That is why it is 1,420, not 1,234. Used in `Delay_Percentage` and in tooltips.")

doc.add_heading("8.4.7 Eligible Orders", level=3)
add_code(doc, """CALCULATE(
    DISTINCTCOUNT(cleaned_food_delivery_analytics_dataset[order_id]),
    cleaned_food_delivery_analytics_dataset[cancellation_flag] = FALSE()
)""", caption="Exact measure")
add_para(doc, "Counts unique non-cancelled orders. Value: 12,997. Used as the denominator in `Delay_Percentage`.")

doc.add_heading("8.4.8 Delay_Percentage", level=3)
add_code(doc, """DIVIDE(
    [Delayed Orders],
    [Eligible Orders],
    0
)""", caption="Exact measure")
add_para(doc, "**Value:** 1,420 / 12,997 = 10.93%. **Problem:** same mixed population as `Delay Percentage`. The measure name is also confusingly similar, with an underscore instead of a space. **Use:** preparation-time and partner-experience charts. **Fix:** rename and correct.")

doc.add_heading("8.4.9 Avg_delivery_time", level=3)
add_code(doc, """AVERAGE(cleaned_food_delivery_analytics_dataset[delivery_time_minutes])""", caption="Exact measure")
add_para(doc, "Returns the average delivery time in the current filter context. The measure exists, but the delivery-time card uses a direct average aggregation rather than this measure. That is not wrong, but it is inconsistent. Prefer measures for reusable KPIs.")

doc.add_heading("8.4.10 Delayed Customer Rating", level=3)
add_code(doc, """CALCULATE(
    AVERAGE(cleaned_food_delivery_analytics_dataset[customer_rating]),
    cleaned_food_delivery_analytics_dataset[delayed_delivery_flag] = TRUE()
)""", caption="Exact measure")
add_para(doc, "Returns 4.005. The measure is defined but not used by the current visuals; the chart uses a direct average aggregation instead. This is a good example of measure duplication.")

doc.add_heading("8.4.11 Non-Delayed Customer Rating", level=3)
add_code(doc, """CALCULATE(
    AVERAGE(cleaned_food_delivery_analytics_dataset[customer_rating]),
    cleaned_food_delivery_analytics_dataset[delayed_delivery_flag] = FALSE()
)""", caption="Exact measure")
add_para(doc, "Returns 3.992. Also defined but not used by the current visuals.")

doc.add_heading("8.4.12 Refunded Orders", level=3)
add_code(doc, """CALCULATE(
    DISTINCTCOUNT(cleaned_food_delivery_analytics_dataset[order_id]),
    cleaned_food_delivery_analytics_dataset[refund_flag] = TRUE()
)""", caption="Exact measure")
add_para(doc, "Counts unique refunded orders in the current filter context. Used in `Refund Percentage`.")

doc.add_heading("8.4.13 Orders by Delay Status", level=3)
add_code(doc, """DISTINCTCOUNT(cleaned_food_delivery_analytics_dataset[order_id])""", caption="Exact measure")
add_para(doc, "A context-sensitive order count used in the refund-rate tooltip. It is functionally similar to `Order Count`. The duplicate naming is a maintainability issue.")

doc.add_heading("8.4.14 Refund Percentage", level=3)
add_code(doc, """DIVIDE(
    [Refunded Orders],
    [Orders by Delay Status],
    0
)""", caption="Exact measure")
add_para(doc, "**Value in the delayed context:** 179 / 1,420 = 12.61%. **Value in the non-delayed context:** 439 / 13,580 = 3.23%. **Formatting:** the measure returns a ratio, not a percentage number. The chart displays 0.128 and 0.032 because the axis is decimal. That is consistent with the measure, but it is easy to misread. Label the axis as a ratio or multiply by 100.")

doc.add_heading("8.4.15 Average Final Amount Paid", level=3)
add_code(doc, """AVERAGE(cleaned_food_delivery_analytics_dataset[final_amount_paid])""", caption="Exact measure")
add_para(doc, "Returns 118.39 for delayed orders and 119.16 for non-delayed orders. The difference is small. This is not a measure of profit or net revenue.")

doc.add_heading("8.5 Measure versus calculated column", level=2)
add_table(doc,
    ["Aspect", "Calculated column", "Measure"],
    [
        ["Evaluation", "Row by row at refresh", "At query time in filter context"],
        ["Stored", "Yes, in the model", "No, calculated on demand"],
        ["Use", "Grouping, slicing, sorting", "KPIs, rates, dynamic totals"],
        ["Example", "Distance Range", "Delay_rate"],
        ["Cost", "Memory and refresh time", "Query time"],
        ["Rule of thumb", "Use for row-level attributes", "Use for aggregations"],
    ],
    widths=[1.2, 2.55, 2.55], font_size=8.4)

doc.add_heading("8.6 Report pages and visuals", level=2)
add_para(doc, "The report has three pages and no slicers. Navigation is handled by page-navigator buttons. The page size is 1920 x 1080, with a warm palette: dark purple (#3B2438), coral (#D96C5F), mauve (#A78B9A), amber (#E6A23C) and a light background (#F7F3F0).")

doc.add_heading("8.6.1 Delivery Performance page", level=3)
add_image(doc, os.path.join(SHOT, "Delivery_Performance_Overview.jpg"), 6.2,
          "Delivery Performance page. Source: Screenshots/Delivery_Performance_Overview.jpg")
add_table(doc,
    ["Visual", "Type", "Fields", "Purpose"],
    [
        ["Total Orders", "Card", "Distinct count of order_id", "Volume"],
        ["Delay Rate", "Card", "Delay_rate", "Headline delay"],
        ["Cancellation Rate", "Card", "Cancellation_Rate", "Cancellation"],
        ["Refund Rate", "Card", "refund_rate", "Refund"],
        ["Avg Delivery Time", "Card", "Average delivery_time_minutes", "Duration"],
        ["Delivery Delay Trend", "Line", "order_month; Delay Percentage", "Monthly trend"],
        ["Hourly Delivery Delay Trend", "Line", "order_hour; Delay_rate", "Hourly trend"],
        ["Delay Rate Across City Tiers", "Column", "city_tier; Delay Percentage", "City comparison"],
        ["Order Status Overview", "Donut", "Order Status Category; Order Count", "Status mix"],
        ["Food Flow", "Page navigator", "-", "Navigation"],
    ],
    widths=[1.6, 0.8, 2.1, 1.6], font_size=7.8)
add_para(doc, "**Key inconsistency.** The KPI card uses `Delay_rate` (9.47%). The monthly and city charts use `Delay Percentage` (10.93%). The hourly chart uses `Delay_rate` again. So the page mixes two definitions. This is the single most important dashboard fix.")

doc.add_heading("8.6.2 Operational Performance page", level=3)
add_image(doc, os.path.join(SHOT, "Operational_Performance_Analysis.jpg"), 6.2,
          "Operational Performance page. Source: Screenshots/Operational_Performance_Analysis.jpg")
add_table(doc,
    ["Visual", "Type", "Fields", "Purpose"],
    [
        ["Avg Delivery Time", "Card", "Average delivery_time_minutes", "Duration"],
        ["Avg Delivery Distance", "Card", "Average delivery_distance_km", "Distance"],
        ["Avg Delivery Efficiency", "Card", "Average delivery_efficiency_score", "Efficiency"],
        ["Avg Preparation Time", "Card", "Average preparation_time_minutes", "Kitchen"],
        ["Average Delivery Time by Distance", "Column", "Distance Range; average delivery time", "Distance"],
        ["Traffic Level vs Average Delivery Time", "Scatter", "traffic_level_score; average delivery time", "Traffic"],
        ["Weather Severity vs Average Delivery Time", "Scatter", "weather_severity_score; average delivery time", "Weather"],
        ["Reported Delay Rate by Preparation Time", "Line", "Preparation Time Range; Delay_Percentage", "Preparation"],
        ["Reported Delay Rate by Partner Experience", "Bar", "Experience Group; Delay_Percentage", "Experience"],
        ["Delivery Efficiency vs Delivery Time", "Scatter", "efficiency; average delivery time", "Efficiency"],
    ],
    widths=[2.1, 0.75, 2.0, 1.25], font_size=7.6)
add_para(doc, "**Key issue.** The preparation and experience charts use `Delay_Percentage`, which mixes the numerator and denominator. The corrected rates are flatter than the dashboard suggests. The distance chart is the most reliable visual on the page.")

doc.add_heading("8.6.3 Customer and Finance page", level=3)
add_image(doc, os.path.join(SHOT, "Customer_and_Financial_Analysis.jpg"), 6.2,
          "Customer and Finance page. Source: Screenshots/Customer_and_Financial_Analysis.jpg")
add_table(doc,
    ["Visual", "Type", "Fields", "Purpose"],
    [
        ["Avg Order Value", "Card", "Average order_value", "Basket"],
        ["Avg Customer Rating", "Card", "Average customer_rating", "Satisfaction"],
        ["Total Discount", "Card", "Sum discount_amount", "Discount"],
        ["Avg Delivery Fees", "Card", "Average delivery_fee", "Fee"],
        ["Total Tips", "Card", "Sum tip_amount", "Tip"],
        ["Reported Delay Rate by Customer Segment", "Pie", "Customer Segment; Delay_Percentage", "Premium"],
        ["Reported Delay Rate by Promo Code Usage", "Column", "promo_code_used; Delay_Percentage", "Promo"],
        ["Average Customer Rating by Delay Status", "Column", "delayed flag; average rating", "Rating"],
        ["Refund Rate by Delay Status", "Column", "delayed flag; Refund Percentage", "Refund"],
        ["Average Final Amount Paid by Delay Status", "Bar", "delayed flag; average final amount", "Finance"],
    ],
    widths=[2.1, 0.75, 2.0, 1.25], font_size=7.6)
add_para(doc, "**Key issue.** The segment and promo charts use the mixed `Delay_Percentage`. The refund chart is the strongest visual on the page because the gap is large and the measure is appropriate within each delay status. The rating chart is visually flat, which is consistent with the test.")

doc.add_heading("8.7 How to fix the delay measures", level=2)
add_para(doc, "A clean model should have three clearly named measures:")
add_code(doc, """-- 1. Headline: all orders
Flagged Delay Rate (All) =
DIVIDE(
    CALCULATE(
        COUNTROWS(cleaned_food_delivery_analytics_dataset),
        cleaned_food_delivery_analytics_dataset[delayed_delivery_flag] = TRUE()
    ),
    COUNTROWS(cleaned_food_delivery_analytics_dataset),
    0
)

-- 2. Operational: non-cancelled orders, both numerator and denominator
Flagged Delay Rate (Eligible) =
DIVIDE(
    CALCULATE(
        COUNTROWS(cleaned_food_delivery_analytics_dataset),
        cleaned_food_delivery_analytics_dataset[delayed_delivery_flag] = TRUE(),
        cleaned_food_delivery_analytics_dataset[cancellation_flag] = FALSE()
    ),
    CALCULATE(
        COUNTROWS(cleaned_food_delivery_analytics_dataset),
        cleaned_food_delivery_analytics_dataset[cancellation_flag] = FALSE()
    ),
    0
)

-- 3. Diagnostic: any positive difference
Estimate Miss Rate =
DIVIDE(
    CALCULATE(
        COUNTROWS(cleaned_food_delivery_analytics_dataset),
        cleaned_food_delivery_analytics_dataset[delivery_time_difference] > 0
    ),
    COUNTROWS(cleaned_food_delivery_analytics_dataset),
    0
)""", caption="Recommended replacement measures")
add_para(doc, "**Expected values.** All = 9.47%; eligible = 9.49%; estimate miss = 47.77%. If the business wants a percentage number rather than a ratio, multiply by 100 and format consistently. Do not mix conventions across cards.")

doc.add_heading("8.8 Dashboard design lessons", level=2)
add_bullets(doc, [
    "A KPI card and a chart on the same page must use the same definition, or the page must label the difference clearly.",
    "A percentage measure should either return a ratio and be formatted as a percentage, or return a number and be labelled as a percentage. Do not mix.",
    "A donut chart with overlapping categories will not sum to 100%. Use mutually exclusive categories and say so.",
    "A page navigator is not a slicer. The report has no way to filter by month, city, segment or delay status.",
    "A hard-coded file path makes refresh fragile.",
    "Duplicate measure names (`Delay Percentage` and `Delay_Percentage`) create maintenance risk.",
    "A calculated column with a typo or an inconsistent label is hard to audit.",
])

# CHAPTER 9
doc.add_heading("Chapter 9. Thinking Like a Business Analyst", level=1)
doc.add_heading("9.1 The insight ladder", level=2)
add_para(doc, "A data point is not an insight. The project uses a six-step ladder:")
add_table(doc,
    ["Step", "Question", "Example"],
    [
        ["Data", "What is the number?", "Distance correlation is 0.864"],
        ["Information", "What pattern does it show?", "Longer distances have longer delivery times"],
        ["Insight", "Why does it matter?", "Distance is the dominant duration driver"],
        ["Implication", "What does it mean for the business?", "ETA and dispatch must reflect distance"],
        ["Decision", "What will we do?", "Review ETA by distance band"],
        ["Recommendation", "What exactly should happen?", "Build zone-based ETAs and monitor ETA error"],
    ],
    widths=[1.0, 2.1, 3.55], font_size=8.4)

doc.add_heading("9.2 Worked example: distance", level=2)
add_para(doc, "**Data.** Distance correlation with delivery time is 0.864; average delivery time is 46.40 minutes at 0-2 km and 112.95 minutes above 15 km.")
add_para(doc, "**Information.** Delivery time rises steeply with distance.")
add_para(doc, "**Insight.** Distance is the strongest operational correlate of duration in the dataset. The reported delay rate is much flatter because the estimate also rises with distance.")
add_para(doc, "**Implication.** A single service promise for all distances is unrealistic. The platform needs distance-aware ETAs and dispatch rules.")
add_para(doc, "**Decision.** Review ETA and dispatch by distance band before investing in broad traffic or weather models.")
add_para(doc, "**Recommendation.** Build zone-based ETAs, measure mean absolute ETA error by band, and pilot a long-distance dispatch change.")

doc.add_heading("9.3 Worked example: refunds", level=2)
add_para(doc, "**Data.** Refund rate is 12.61% for delayed orders and 3.23% for non-delayed orders; odds ratio 4.32; p = 1.27e-63.")
add_para(doc, "**Information.** Refunds are much more common among flagged delayed orders.")
add_para(doc, "**Insight.** Delay is a strong refund signal, but 71% of refunds are not linked to a flagged delay.")
add_para(doc, "**Implication.** A delay-only refund strategy would miss most refunds. The business needs reason capture and a broader triage process.")
add_para(doc, "**Decision.** Build a refund triage process that prioritises delayed orders but captures a reason for every refund.")
add_para(doc, "**Recommendation.** Add refund reason and amount fields, route non-delay refunds to the right team, and measure resolution time.")

doc.add_heading("9.4 Worked example: peak hours", level=2)
add_para(doc, "**Data.** 22:00 has a 12.25% delay rate, 21:00 11.20%, 13:00 10.79%, 09:00 7.68%.")
add_para(doc, "**Information.** The observed rate is highest in the late evening and at lunch.")
add_para(doc, "**Insight.** The pattern is suggestive, but the overall hourly test is not significant (p = 0.343).")
add_para(doc, "**Implication.** A large reallocation would be premature. A small pilot is justified.")
add_para(doc, "**Decision.** Run a limited capacity pilot at 22:00 and 13:00 with a comparison period.")
add_para(doc, "**Recommendation.** Measure delay, duration, cancellation and refund before and after, and calculate cost per avoided delay.")

doc.add_heading("9.5 How to avoid causal overreach", level=2)
add_bullets(doc, [
    "Use 'associated with' for observational relationships.",
    "Use 'may contribute' only when there is a plausible mechanism and a consistent pattern.",
    "Do not say 'distance causes delay' from a correlation. Say 'distance is strongly associated with longer delivery time'.",
    "Do not say 'delays cause refunds' from a crosstab. Say 'refunds are strongly associated with the supplied delay flag'.",
    "Do not say 'traffic does not matter' from a weak score. Say 'the available traffic score is weakly associated and its definition is undocumented'.",
    "State what would change your mind. That is a sign of analytical maturity.",
])

doc.add_heading("9.6 How to handle contradictory sources", level=2)
add_para(doc, "This project has three contradictions: the delay measure, the SQL row count and the source README counts. The method is the same each time:")
add_bullets(doc, [
    "Identify the exact numbers and where they come from.",
    "Check the row count and denominator first.",
    "Check data types and import settings.",
    "Choose the source that is used by the reproducible pipeline and matches independent checks.",
    "Document the discrepancy and the decision.",
    "Do not silently overwrite the conflicting number.",
])
add_para(doc, "**Result.** The cleaned CSV, Python and Power BI all agree on 15,000 rows and 1,420 delayed orders. The SQL output is based on 11,099 rows. The dashboard chart measure is mathematically valid but mixes populations. The source README reports different counts, but the CSV is the analysis file.")

doc.add_heading("9.7 How to write an insight sentence", level=2)
add_para(doc, "A good insight sentence has four parts: finding, evidence, implication and action.")
add_code(doc, """Finding: Refunds are strongly associated with the supplied delay flag.
Evidence: 12.61% of delayed orders were refunded versus 3.23% of non-delayed orders (OR 4.32, p < 0.001).
Implication: Delay is a useful triage signal, but 71% of refunds are outside the flag, so reason capture is needed.
Action: Build a refund triage process and add refund reason and amount fields.""", caption="Insight sentence template")
add_para(doc, "**Weak version:** 'Delays are causing refunds.' It is causal, unsupported and ignores the 71%.")
add_para(doc, "**Strong version:** 'Refunds are strongly associated with the supplied delay flag, but most refunds are not flagged as delayed. The business should use the flag for triage while capturing reasons for the larger group.'")

doc.add_heading("9.8 How to prioritise recommendations", level=2)
add_table(doc,
    ["Criterion", "High priority", "Medium priority", "Future"],
    [
        ["Evidence strength", "Strong and consistent", "Suggestive", "Weak or missing"],
        ["Implementation cost", "Low", "Moderate", "High"],
        ["Data availability", "Current data", "Small pilot", "New data"],
        ["Example", "Fix the delay measure; distance-aware ETA", "Peak-hour pilot; preparation monitoring", "Refund amount; partner IDs"],
    ],
    widths=[1.3, 1.9, 1.7, 1.7], font_size=8.2)

doc.add_heading("9.9 Stakeholder communication", level=2)
add_bullets(doc, [
    "**Executives:** one headline, one decision, one caveat. Do not start with the correlation matrix.",
    "**Operations:** the distance and preparation patterns, plus a pilot design.",
    "**Finance:** the refund association and the missing refund amount. Do not invent a loss.",
    "**Data team:** the definition, the SQL import, the Power Query path and the measure fix.",
    "**Restaurant partners:** the preparation-time gap, not a blanket blame.",
])

# CHAPTER 10
doc.add_heading("Chapter 10. Interview Preparation", level=1)
doc.add_heading("10.1 The two-minute explanation", level=2)
add_para(doc, "Use this structure: problem, data, method, finding, limitation, recommendation.")
add_callout(doc, "Two-minute script",
    "This project looks at delivery delays for a food delivery platform. I used a 15,000-order dataset with 30 raw columns. I cleaned it in Python, ran 20 business queries in MySQL, tested the patterns statistically and built a three-page Power BI dashboard. "
    "The headline delay rate is 9.47% across all orders and 9.49% across non-cancelled orders. The dataset also has a broader estimate-miss rate of 47.77%, because 5,745 orders were 1-10 minutes late without being flagged. "
    "Distance is the strongest correlate of delivery time, while traffic, weather, city tier, premium status and promo use are weak or not significant. Refunds are strongly associated with the delay flag, 12.61% versus 3.23%, but 71% of refunds are not linked to a flagged delay. "
    "I recommended fixing the delay definition, using distance-aware ETAs, building a refund triage process and running a small peak-hour pilot. The main limitation is that the dataset has no refund amounts, partner IDs or delivery costs, so I do not claim a financial loss or a causal effect.")

doc.add_heading("10.2 The five-minute explanation", level=2)
add_para(doc, "Add the following detail to the two-minute version:", bold=True)
add_bullets(doc, [
    "The raw file had 150 missing values in partner rating, customer rating and tip. I used mean imputation and documented the 150-row financial mismatch.",
    "The supplied delay flag is an 11-minute threshold. The calculated flag is any positive difference.",
    "I used chi-square for categorical comparisons, Mann-Whitney for ratings and delivery time, and Spearman for distance.",
    "The city, festival, premium and promo tests were not significant. The refund association was very strong.",
    "The dashboard had a measurement inconsistency: the KPI used 9.47%, but several charts used 10.93% because the numerator included cancelled orders while the denominator excluded them.",
    "The SQL output document was based on 11,099 rows and text-typed booleans, so I treated it as a draft and used the 15,000-row Python and Power BI results for the final analysis.",
])

doc.add_heading("10.3 Python and pandas questions", level=2)
qa = [
    ("Why did you use pandas?", "It is well suited to tabular cleaning, grouping, validation and export. The dataset is small enough to inspect fully."),
    ("How did you check duplicates?", "I checked both fully duplicated rows and duplicate order IDs. Both were zero."),
    ("Why mean imputation?", "It is simple and preserves the mean at a 1% missing rate. I documented the variance compression and the 150-row financial mismatch. A more rigorous version would use a missing indicator or multiple imputation."),
    ("Why not remove outliers?", "The IQR flags were plausible business values: low ratings, high-value orders and unusual delivery gaps. Removing them would distort the analysis."),
    ("What is the difference between a column and a measure?", "A calculated column is computed row by row and stored. A measure is computed at query time in the filter context."),
    ("How did you validate the financial formula?", "I used np.isclose with a tolerance of 0.0001. Exact equality produced 14,638 false mismatches due to floating point. The real mismatches were 150, exactly the imputed-tip rows."),
    ("How would you improve the cleaning?", "Add a missing indicator, use a more robust imputation, recompute or preserve the financial identity, and add automated tests for row count, nulls and formula agreement."),
    ("What was the hardest data quality issue?", "The two delay flags and the denominator. The SQL import issue was also significant."),
]
for q,a in qa:
    add_para(doc, "**Q: "+q+"**", space_after=2)
    add_para(doc, "A: "+a)

doc.add_heading("10.4 SQL questions", level=2)
qa = [
    ("How did you structure the SQL analysis?", "Four files: validation and delivery performance, time and city, operational and customer, financial and refund. Twenty questions in total."),
    ("Why use SUM(flag = 1)?", "In MySQL, a boolean expression returns 1 or 0, so summing it counts true rows. It requires a numeric flag."),
    ("Why did the SQL delay rate show 0.00?", "The flags appear to have been imported as text. The comparison to 1 failed, so the sum was zero. The fix is to cast or import as BOOLEAN/BIT."),
    ("Why did the SQL tables sum to 11,099?", "The MySQL table used for the stored outputs was not the full 15,000-row file. The cause is undocumented. The Python and Power BI results use 15,000."),
    ("What is the difference between WHERE and HAVING?", "WHERE filters rows before grouping; HAVING filters groups after aggregation."),
    ("How would you validate the SQL?", "Compare row counts, headline KPIs and flag combinations to Python. Add a reconciliation query and a data type check."),
    ("How would you optimise a large version?", "Use appropriate indexes, avoid functions on indexed columns in WHERE, pre-aggregate where possible, and consider a star schema."),
    ("What is the grain of the table?", "One row per order, with order_id as the unique key."),
]
for q,a in qa:
    add_para(doc, "**Q: "+q+"**", space_after=2)
    add_para(doc, "A: "+a)

doc.add_heading("10.5 Statistics questions", level=2)
qa = [
    ("Why use chi-square?", "It tests whether two categorical variables are independent. I used it for city tier, festival, premium, promo and delay status."),
    ("Why use Mann-Whitney?", "It compares two independent groups without assuming normality. I used it for customer ratings and delivery time by delay status."),
    ("Why use Spearman?", "It measures monotonic association and is robust to non-linearity and outliers. I used it for distance and delivery time."),
    ("What does p = 0.05 mean?", "It is the threshold for rejecting the null hypothesis. It is not the probability that the null is true."),
    ("Why is a small p-value not enough?", "It does not measure effect size. With 15,000 rows, small differences can be significant. Report the effect and its business relevance."),
    ("Why was the traffic chi-square tricky?", "The raw score had 91 categories, many sparse. The expected-frequency assumption was violated. The test is only a rough check; the correlation is the more stable summary."),
    ("What is the difference between correlation and causation?", "Correlation describes co-movement. Causation requires a design that rules out confounding and reverse causality. This project is observational."),
    ("What is the strongest finding?", "The refund association. It has a large effect (OR 4.32) and a very small p-value."),
    ("What is the weakest finding?", "The time patterns. They are visually interesting but not statistically significant."),
    ("What would you do with more data?", "Add refund amounts and reasons, partner and restaurant IDs, timestamps, city/zone and delivery cost. Then run controlled pilots and a multilevel model."),
]
for q,a in qa:
    add_para(doc, "**Q: "+q+"**", space_after=2)
    add_para(doc, "A: "+a)

doc.add_heading("10.6 Power BI and DAX questions", level=2)
qa = [
    ("How many pages and visuals?", "Three pages: Delivery Performance, Operational Performance, Customer and Finance. The pages contain cards, line charts, column charts, bar charts, scatter plots, a donut and a pie."),
    ("What is the data model?", "A single flat table with 15,000 rows, no relationships and no slicers. The page navigator handles navigation."),
    ("What is filter context?", "The set of filters applied to a calculation at query time, including slicers, page filters, visual axes and cross-filtering."),
    ("What is the difference between SUM and SUMX?", "SUM adds a column. SUMX iterates a table and evaluates an expression row by row. The model does not use SUMX."),
    ("What is DIVIDE?", "A safe division function that returns an alternate result when the denominator is zero or blank."),
    ("Why is the delay measure wrong?", "The numerator includes delayed orders that were also cancelled, while the denominator excludes cancellations. The numerator and denominator cover different populations."),
    ("How would you fix it?", "Filter both numerator and denominator to non-cancelled orders, or relabel the chart. Add a separate all-order and estimate-miss measure."),
    ("Why does the donut sum to 15,000?", "The Order Status Category uses a priority SWITCH, so the categories are mutually exclusive. Delayed and refunded orders are counted in the earlier category."),
    ("Why is the efficiency score dangerous?", "It is strongly correlated with delivery time, but its formula is undocumented. It may be derived from time, so it is not an independent cause."),
    ("What would you add to the dashboard?", "Slicers for month, city tier, premium and delay status; denominator notes; a data-quality page; confidence intervals for segment comparisons."),
]
for q,a in qa:
    add_para(doc, "**Q: "+q+"**", space_after=2)
    add_para(doc, "A: "+a)

doc.add_heading("10.7 Business questions", level=2)
qa = [
    ("What is the main business problem?", "Customers are complaining about late deliveries, refunds are rising and partners are unhappy. The analysis tests how often delays occur, what they are associated with and what to do next."),
    ("What is the headline delay rate?", "9.47% across all orders, 9.49% across non-cancelled orders. The result is stable."),
    ("Why is the estimate-miss rate 47.77%?", "Any positive difference counts. 5,745 orders were only 1-10 minutes late and were not flagged."),
    ("What is the strongest operational driver?", "Distance. It has a 0.864 correlation with delivery time and explains about 74.6% of the variance in a simple linear sense."),
    ("What about traffic and weather?", "Weak. The correlations are 0.163 and 0.136, the grouped tests are not significant and the definitions are undocumented."),
    ("What about city tier?", "No significant difference. The all-order rates are 9.32%, 9.05% and 9.75%; p = 0.462."),
    ("What about premium customers?", "Slightly higher delay rate, 9.88% vs 9.31%, but not significant (p = 0.294). They spend more, so service recovery may still matter."),
    ("What about promo users?", "No meaningful difference. 9.33% vs 9.57%; p = 0.637."),
    ("What about refunds?", "Strong association: 12.61% vs 3.23%, OR 4.32. But 71% of refunds are not linked to a flagged delay and refund amounts are missing."),
    ("What about cancellations?", "No association with the delay flag. 13.10% vs 13.38%; p = 0.798."),
    ("What about customer ratings?", "No material difference. 4.01 vs 3.99; p = 0.632. The rating process is undocumented."),
    ("What is the main recommendation?", "Fix the definition, use distance-aware ETA, build refund triage, run a small peak-hour pilot and collect the missing data."),
    ("What can you not say?", "You cannot calculate refund loss, delivery cost, margin or ROI. You cannot identify restaurants, partners, cities or customers. You cannot prove causation."),
    ("What would you do in the first 30 days?", "Definition workshop, measure fix, SQL re-import, dashboard labels and a distance-band ETA baseline."),
]
for q,a in qa:
    add_para(doc, "**Q: "+q+"**", space_after=2)
    add_para(doc, "A: "+a)

doc.add_heading("10.8 Behavioural and judgement questions", level=2)
qa = [
    ("Tell me about a time you found a data quality issue.", "Use the SQL 11,099-row or the two-delay-flag story. Explain how you found it, how you verified it and how you communicated it."),
    ("How do you handle conflicting stakeholders?", "Separate the definition question from the data question. Agree the numerator and denominator first, then reconcile the numbers."),
    ("How do you explain a non-significant result?", "Say what the data does and does not show. Do not turn 'not significant' into 'no effect'."),
    ("How do you prioritise?", "Evidence strength, implementation cost and data availability. Fix definitions first, then high-evidence operational changes, then data collection."),
    ("What is your biggest limitation?", "The dataset is observational and lacks cost, reason and identifier data. I state that rather than inventing a financial impact."),
    ("How do you present to executives?", "One headline, one decision, one caveat. Put the detail in the appendix."),
]
for q,a in qa:
    add_para(doc, "**Q: "+q+"**", space_after=2)
    add_para(doc, "A: "+a)

# CHAPTER 11
doc.add_heading("Chapter 11. Completion Checklist", level=1)
doc.add_heading("11.1 Business understanding", level=2)
add_bullets(doc, [
    "Can you explain the business problem in one sentence?",
    "Can you name the stakeholders and what each needs?",
    "Can you list the 20 business questions?",
    "Can you explain why the dataset cannot answer some of them?",
])
doc.add_heading("11.2 Data understanding", level=2)
add_bullets(doc, [
    "Can you state the grain, row count and column count?",
    "Can you define every column, including the two derived columns?",
    "Can you explain the difference between the two delay flags?",
    "Can you explain the 150 missing rows and the imputation consequence?",
    "Can you list the missing identifiers and cost fields?",
])
doc.add_heading("11.3 Python", level=2)
add_bullets(doc, [
    "Can you reproduce the DQA, cleaning and EDA notebooks from the project root?",
    "Can you explain `np.isclose` and why exact equality failed?",
    "Can you explain the crosstab of the two flags?",
    "Can you reproduce the correlation matrix and the tests?",
    "Can you explain why outliers were retained?",
])
doc.add_heading("11.4 SQL", level=2)
add_bullets(doc, [
    "Can you explain the purpose of each of the four SQL files?",
    "Can you write the city, hour, month and refund queries from memory?",
    "Can you explain why the SQL output showed 0.00 delay rates?",
    "Can you explain why the SQL tables summed to 11,099?",
    "Can you write the fix for text-typed booleans?",
])
doc.add_heading("11.5 Statistics", level=2)
add_bullets(doc, [
    "Can you explain chi-square, Mann-Whitney and Spearman in plain language?",
    "Can you interpret a p-value correctly?",
    "Can you explain why the traffic test was grouped?",
    "Can you distinguish statistical significance from business importance?",
    "Can you state the strongest and weakest findings?",
])
doc.add_heading("11.6 Power BI and DAX", level=2)
add_bullets(doc, [
    "Can you explain the model, the single table and the lack of relationships?",
    "Can you explain the difference between a calculated column and a measure?",
    "Can you write `DIVIDE`, `CALCULATE`, `COUNTROWS` and `DISTINCTCOUNT`?",
    "Can you explain the delay measure inconsistency?",
    "Can you explain why the donut sums to 15,000?",
    "Can you propose three dashboard improvements?",
])
doc.add_heading("11.7 Communication", level=2)
add_bullets(doc, [
    "Can you give a two-minute project explanation?",
    "Can you give a five-minute explanation with technical detail?",
    "Can you explain the main finding without using jargon?",
    "Can you state the limitations without undermining the work?",
    "Can you give a recommendation that is specific and sequenced?",
])
doc.add_heading("11.8 Portfolio and GitHub", level=2)
add_bullets(doc, [
    "Is the README free of unverified numbers?",
    "Are the screenshots referenced with correct filenames?",
    "Are the notebooks runnable from the project root?",
    "Are large data files handled appropriately?",
    "Is the licence status stated?",
    "Are the SQL and Power BI limitations documented?",
    "Is the business report consistent with the README?",
    "Is the learning guide consistent with the notebooks?",
])
doc.add_heading("11.9 Red flags to avoid", level=2)
add_bullets(doc, [
    "Saying 'delays cause refunds' from a crosstab.",
    "Saying 'traffic does not matter' from a weak, undocumented score.",
    "Reporting 47.77% as the headline delay rate.",
    "Reporting 10.93% as the eligible delay rate.",
    "Ignoring the 11,099-row SQL output.",
    "Inventing refund amounts, delivery costs or currency symbols.",
    "Calling the supplied flag a customer complaint count.",
    "Presenting a city-tier difference as significant when p = 0.462.",
    "Using the efficiency score as a causal driver.",
])
doc.add_heading("11.10 Next steps", level=2)
add_bullets(doc, [
    "Fix the delay definition and the Power BI measure.",
    "Re-import the full data into MySQL and rerun the 20 queries.",
    "Add refund reason and amount fields.",
    "Add restaurant, partner, customer, city and zone identifiers.",
    "Add timestamps and delivery cost.",
    "Run a distance-aware ETA pilot and a peak-hour capacity pilot.",
    "Validate the traffic, weather and efficiency definitions.",
    "Update the README, insights report and dashboard after the fixes.",
])

# APPENDIX
doc.add_heading("Appendix A. Formula Sheet", level=1)
add_table(doc,
    ["Formula", "Definition", "Value"],
    [
        ["Delay rate (all)", "delayed / all orders", "9.47%"],
        ["Delay rate (eligible)", "delayed and not cancelled / not cancelled", "9.49%"],
        ["Estimate-miss rate", "difference > 0 / all orders", "47.77%"],
        ["Tolerance-band rate", "0 < difference <= 10 / all orders", "38.30%"],
        ["Cancellation rate", "cancelled / all orders", "13.35%"],
        ["Refund rate", "refunded / all orders", "4.12%"],
        ["Refund rate, delayed", "refunded and delayed / delayed", "12.61%"],
        ["Refund rate, non-delayed", "refunded and not delayed / not delayed", "3.23%"],
        ["Odds ratio", "(179 x 13,141) / (1,241 x 439)", "4.32"],
        ["Average delivery time", "mean(delivery_time_minutes)", "94.14"],
        ["Average difference", "mean(actual - estimated)", "-0.0014"],
        ["Distance R-squared", "0.864 squared", "74.6%"],
        ["Preparation R-squared", "0.394 squared", "15.5%"],
        ["Traffic R-squared", "0.163 squared", "2.7%"],
        ["Weather R-squared", "0.136 squared", "1.9%"],
        ["Efficiency R-squared", "-0.819 squared", "67.1%"],
    ],
    widths=[1.65, 3.4, 1.1], font_size=8.2, align_center=True)

doc.add_heading("Appendix B. File Audit", level=1)
add_table(doc,
    ["File", "Status", "What it contributed"],
    [
        ["Data/food_delivery_analytics_dataset.csv", "Inspected", "Raw data, nulls, dtypes"],
        ["Data/cleaned_food_delivery_analytics_dataset.csv", "Inspected", "Primary analysis file"],
        ["Notebooks/04_Data_Quality_Assessment.ipynb", "Inspected", "DQA code and outputs"],
        ["Notebooks/05_Data_Cleaning_and_Preparation.ipynb", "Inspected", "Imputation, derived columns, export"],
        ["Notebooks/06_Python_EDA_and_Statistical_Analysis.ipynb", "Inspected", "EDA, correlations, tests"],
        ["Sql/01_Data_Validation_and_Delivery_Performance.sql", "Inspected", "Q1-Q5"],
        ["Sql/02_Time_and_City_Analysis.sql", "Inspected", "Q6-Q10"],
        ["Sql/03_Operational_and_Customer_Analysis.sql", "Inspected", "Q11-Q17"],
        ["Sql/04_Financial_and_Refund_Analysis.sql", "Inspected", "Q18-Q20"],
        ["Reports/01_Business_Understanding.md", "Inspected", "Problem framing"],
        ["Reports/02_Dataset_Discovery_and_Initial_Exploration.md", "Inspected", "Data inventory"],
        ["Reports/03_Food_Delivery_Analytics_Excel_Results_Report.pdf", "Inspected", "Excel checks"],
        ["Reports/04_SQL_Business_Analysis_Results.docx", "Inspected", "SQL reconciliation"],
        ["PowerBI/Food_Delivery_Analytics.pbix", "Inspected", "Pages, model, DAX, calculated columns"],
        ["Screenshots/Delivery_Performance_Overview.jpg", "Inspected", "Dashboard page 1"],
        ["Screenshots/Operational_Performance_Analysis.jpg", "Inspected", "Dashboard page 2"],
        ["Screenshots/Customer_and_Financial_Analysis.jpg", "Inspected", "Dashboard page 3"],
        ["~$DOC.docx", "Not a document", "Word lock file"],
    ],
    widths=[3.0, 1.0, 2.65], font_size=8.0)

doc.add_heading("Appendix C. Glossary", level=1)
add_table(doc,
    ["Term", "Meaning"],
    [
        ["Grain", "What one row represents"],
        ["Flag", "A true/false indicator"],
        ["Denominator", "The population used as the base of a rate"],
        ["Eligible order", "A non-cancelled order, used as the operational denominator"],
        ["Estimate-miss", "Actual delivery time greater than estimated, by any amount"],
        ["Tolerance band", "The 1-10 minute late range that is not flagged"],
        ["Pearson correlation", "Linear association between two numeric variables"],
        ["Spearman correlation", "Monotonic association based on ranks"],
        ["Chi-square", "Test of independence for categorical variables"],
        ["Mann-Whitney U", "Non-parametric test for two independent groups"],
        ["p-value", "Probability of the observed result under the null hypothesis"],
        ["Odds ratio", "Ratio of odds of an outcome between two groups"],
        ["Filter context", "The filters applied to a DAX calculation"],
        ["Calculated column", "A row-level column stored in the model"],
        ["Measure", "A dynamic aggregation evaluated at query time"],
    ],
    widths=[1.5, 5.1], font_size=8.4)

doc.add_heading("Appendix D. Not Available / Requires Verification", level=1)
add_table(doc,
    ["Item", "Status", "Impact"],
    [
        ["Dataset licence", "Not identified", "Reuse and publication rights"],
        ["Currency", "Not documented in CSV", "Financial interpretation"],
        ["City tier definitions", "Not documented", "Location interpretation"],
        ["Traffic score definition", "Not documented", "Operational interpretation"],
        ["Weather score definition", "Not documented", "Operational interpretation"],
        ["Efficiency score formula", "Not documented", "Causal interpretation"],
        ["Weekday mapping", "Not documented", "Day-of-week interpretation"],
        ["Refund amount", "Not available", "Refund loss and ROI"],
        ["Refund reason", "Not available", "Root cause"],
        ["Delivery cost", "Not available", "Margin"],
        ["Complaint records", "Not available", "Customer pain"],
        ["Restaurant/partner IDs", "Not available", "Accountability"],
        ["Customer ID", "Not available", "Repeat behaviour"],
        ["City/zone", "Not available", "Location analysis"],
        ["Full timestamps", "Not available", "Exact peak and seasonality"],
    ],
    widths=[2.0, 1.7, 2.95], font_size=8.2)

doc.add_heading("Appendix E. One-Page Revision Sheet", level=1)
add_callout(doc, "Remember these ten numbers",
    "15,000 orders | 1,420 delayed (9.47%) | 1,234 non-cancelled delayed (9.49%) | 2,003 cancelled (13.35%) | 618 refunded (4.12%) | 5,745 late by 1-10 minutes | 7,165 estimate misses (47.77%) | 12.61% refund rate for delayed | 3.23% refund rate for non-delayed | 0.864 distance correlation.")
add_callout(doc, "Remember these five cautions",
    "Do not mix the delay numerator and denominator. Do not treat 47.77% as the headline delay rate. Do not call the supplied flag a complaint count. Do not claim causation from a crosstab. Do not calculate refund loss without refund amounts.")
add_callout(doc, "Remember these five recommendations",
    "Fix the definition. Use distance-aware ETA. Build refund triage. Pilot peak-hour capacity. Collect refund reason, amount, partner ID and delivery cost.")

doc.save(os.path.join(ROOT, "Food_Delivery_Analytics_Complete_Project_Learning_Guide.docx"))
print("Saved learning guide docx")
