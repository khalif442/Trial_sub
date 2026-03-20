import pandas as pd

# define trial goal
goals = [
    "Scheduling.Shift.Created",
    "Mobile.Schedule.Loaded ",
    "PunchClock.PunchedIn",
    "Scheduling.Shift.Approved"
]

def build_goal_table(df):
    # Filter relevant activities
    goal_df = df[df["activity_name"].isin(goals)].copy()

    # Create binary flags
    goal_df["did_activity"] = 1
    pivot = goal_df.pivot_table(
        index="organization_id",
        columns="activity_name",
        values="did_activity",
        aggfunc="max"
    ).fillna(0)
    
    # Rename columns (cleaner)
    pivot.columns = [
        "viewed_schedule",
        "created_shift",
        "used_punch_clock",
        "approved_shift"
    ]
    return pivot.reset_index()

def build_activation_table(goal_table, df):
    # Add conversion info
    conversion = df.groupby("organization_id")["converted"].max().reset_index()
    final = goal_table.merge(conversion, on="organization_id", how="left")
    
    # Activation logic
    final["activated"] = (
        (final["viewed_schedule"] == 1) &
        (final["created_shift"] == 1) &
        (final["used_punch_clock"] == 1) &
        (final["approved_shift"] == 1)
    ).astype(int)
    return final