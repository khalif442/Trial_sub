== Overview
This project analyzes user behavior during a 30-day free trial to define Trial Activation — a set of key actions that indicate a user has experienced the core value of the product.

The goal is to:

- Identify behaviors that drive conversion
- Define measurable trial goals
- Build scalable data models
- Provide actionable product insights


== Dataset
The dataset contains event-level behavioral data for organizations that started a trial between January and March.

Key Columns:
- "organization_id" — Unique identifier for each organization
- "activity_name" — User action performed
- "timestamp" — Event time
- "converted" — Whether the organization converted
- "converted_at" — Time of conversion
- "trial_start" — Trial start date
- "trial_end" — Trial end date


> Task 1 — Data Cleaning & Exploration

Steps Performed:
- Converted timestamp columns to datetime format
- Removed duplicate records
- Standardized column names
- Created derived feature: "days_since_trial_start"
- Performed exploratory data analysis (EDA)

Key Finding:
- Conversion Rate ≈ 21.6% (~1 in 5 organizations)


== Conversion Driver Analysis

Analysis shows that converted organizations consistently perform more core product actions.

High-Impact Activities:

- "Mobile.Schedule.Loaded" (schedule viewing)
- "Scheduling.Shift.Created" (shift creation)
- "PunchClock.PunchedIn" (time tracking)
- "Scheduling.Shift.Approved" (workflow completion)

Insight:

Organizations that engage in operational workflows (not just exploration) are significantly more likely to convert.


== Trial Goal Definition

Trial goals were defined based on actions that reflect real product value:

1. View Schedule → User explores the system
2. Create Shift → User sets up the product
3. Punch In → Real operational usage begins
4. Approve Shift → Business workflow completion

These goals represent a progression from exploration → setup → real usage.


== Data Modeling Approach (SQL)

The transformation follows a layered data warehouse approach:

-- Staging Layer

- "stg_events.sql" — Cleans and standardizes raw event data

-- Marts Layer

- "trial_goals.sql" — Tracks goal completion per organization
- "trial_activation.sql" — Identifies activated organizations

== Activation Definition:

An organization is activated if it completes all core trial goals.


== Task 3 — Product Metrics & Insights

Key Metrics:

- Conversion Rate: ~21.6%
- Activation Rate: Calculated from goal completion
- Activation Impact: Activated users convert significantly more than non-activated users


== Additional Insights:

- Early engagement strongly influences conversion
- Core feature adoption drives product success
- Higher activity volume (engagement depth) correlates with higher conversion
- Most conversions occur within the early phase of the trial


== Visual Analysis

Visualizations include:

- Conversion rate by activation status
- Feature adoption distribution
- Engagement patterns across organizations


== Recommendations

- Guide users toward key actions during onboarding
- Highlight core features early in the trial experience
- Trigger interventions for low-engagement users
- Focus product improvements on high-impact features


=== Assumptions

- Activity logs accurately reflect user behavior
- Activation is defined as completion of selected core actions
- Results are correlational and not strictly causal


=== Tech Stack

- Python (Pandas, NumPy, Matplotlib)
- SQL
- Jupyter Notebook / Python Scripts

=== Project Structure

/py
   cleaning.py
   activation.py
   data.py

/sql
   vip_events.sql
   trial.sql
   trial_activation.sql

README.md
requirements.txt


=== Conclusion

Trial activation is a strong predictor of conversion. Organizations that complete key workflows are significantly more likely to convert to paying customers.

Defining and optimizing for activation can help improve onboarding, increase conversion rates, and drive product success.


== Author ==

Bashiru Mustapha


== Notes

This analysis is based on observed behavioral patterns and should be treated as a hypothesis for further experimentation and product validation.