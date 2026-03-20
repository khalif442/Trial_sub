from cleaning import load_and_clean_data, basic_checks
from activation import build_goal_table, build_activation_table
from data import run_analysis, create_visualizations

# Load data
df = load_and_clean_data("DA task.csv")

# Basic checks
basic_checks(df)

# Build activation tables
goal_table = build_goal_table(df)
final_table = build_activation_table(goal_table, df)

# Run analysis
run_analysis(df, final_table)

# Visualizations
create_visualizations(final_table)
