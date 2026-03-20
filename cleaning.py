import pandas as pd

def load_and_clean_data(file_name):
    
    # Load data 
    df = pd.read_csv(file_name)

    # Modified column names
    df.columns = df.columns.str.lower()

    # Convert datetime to columns
    date_cols = ["timestamp", "converted_at", "trial_start", "trial_end"]
    for col in date_cols:
        df[col] = pd.to_datetime(df[col], errors='coerce')

    # Remove duplicate
    df = df.drop_duplicates()

    # Create features
    df["days_since_trial_start"] = (df["timestamp"]) - df["trial_start"].dt.days

    return df

def basic_checks(df):
    print("\n=== Data info")
    print(df.info())

    print("\n=== missing values ===")
    print(df.isnull().sum())

    print("\n=== Unique org ====")
    print(df["organization_id"].nuniqe())

    print("\n=== conversion rate ===")
    print(df["converted"].mean)