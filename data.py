import pandas as pd

import matplotlib.pyplot as plt

def run_analysis(df, final_table):
    print("\n> PRODUCT METRICS")

    # Conversion rate
    conversion_rate = df["converted"].mean()
    print(f"Conversion Rate: {conversion_rate:.4f}")

    # Activation rate
    activation_rate = final_table["activated"].mean()
    print(f"Activation Rate: {activation_rate:.4f}")

    # Activation vs Conversion
    print("\n> ACTIVATION IMPACT")
    impact = final_table.groupby("activated")["converted"].mean()
    print(impact)

    # Time to convert
    print("\n>TIME TO CONVERT")
    converted_df = df[df["converted"] == True]
    first_trial = converted_df.groupby("organization_id")["trial_start"].min()
    conversion_time = converted_df.groupby("organization_id")["converted_at"].max()
    time_to_convert = (conversion_time - first_trial).dt.days
    print(time_to_convert.describe())

    # Feature adoption
    print("\n> FEATURE ADOPTION")
    feature_usage = df.groupby("activity_name")["organization_id"].nunique()
    feature_usage = feature_usage / df["organization_id"].nunique()
    print(feature_usage.sort_values(ascending=False).head(10))

    # Engagement depth
    print("\n> ENGAGEMENT DEPTH")
    events_per_org = df.groupby("organization_id").size()
    print(events_per_org.describe())
    return impact, feature_usage


def create_visualizations(final_table):

    # Conversion vs Activation
    final_table.groupby("activated")["converted"].mean().plot(kind="bar")
    plt.title("Conversion Rate by Activation Status")
    plt.xlabel("Activated (0 = No, 1 = Yes)")
    plt.ylabel("Conversion Rate")
    plt.show()
