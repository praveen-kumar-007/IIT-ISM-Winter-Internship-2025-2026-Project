import pandas as pd

# -----------------------------------
# Load data
# -----------------------------------
df = pd.read_csv("methane_per_minute.csv")

# Convert timestamp to datetime (important for time series)
df["timestamp"] = pd.to_datetime(df["timestamp"])

# Sort by time
df = df.sort_values("timestamp").reset_index(drop=True)

# -----------------------------------
# Step 1: Create data reliability flag
# -----------------------------------
df["data_estimated"] = df.isnull().any(axis=1).astype(int)

# -----------------------------------
# Step 2: Handle Methane (forward fill)
# -----------------------------------
methane_cols = ["methane_1", "methane_2", "methane_3"]
df[methane_cols] = df[methane_cols].fillna(method="ffill")

# -----------------------------------
# Step 3: Handle Temperature & Humidity (mean fill)
# -----------------------------------
df["temperature_avg"].fillna(df["temperature_avg"].mean(), inplace=True)
df["humidity_avg"].fillna(df["humidity_avg"].mean(), inplace=True)

# -----------------------------------
# Step 4: Final check
# -----------------------------------
print("Remaining null values:\n", df.isnull().sum())

# -----------------------------------
# Save cleaned data
# -----------------------------------
df.to_csv("methane_cleaned.csv", index=False)

print("✅ Data preprocessing completed safely.")
