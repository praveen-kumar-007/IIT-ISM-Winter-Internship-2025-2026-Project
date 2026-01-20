import pandas as pd

# --------------------------------------------------
# 1. Load original dataset
# --------------------------------------------------
data_frame = pd.read_csv("methane_data.csv")

# --------------------------------------------------
# 2. Create timestamp
# --------------------------------------------------
data_frame["timestamp"] = pd.to_datetime(
    data_frame[["year", "month", "day", "hour", "minute", "second"]]
)

# --------------------------------------------------
# 3. Select required columns
#    Methane sensors: MM263, MM264, MM256
#    Temperature: TP1721, TP1711
#    Humidity: RH1722, RH1712
# --------------------------------------------------
data_frame = data_frame[
    [
        "timestamp",
        "MM263", "MM264", "MM256",
        "TP1721", "TP1711",
        "RH1722", "RH1712"
    ]
]

# --------------------------------------------------
# 4. Create averaged temperature & humidity
# --------------------------------------------------
data_frame["temperature_avg"] = data_frame[["TP1721", "TP1711"]].mean(axis=1)
data_frame["humidity_avg"] = data_frame[["RH1722", "RH1712"]].mean(axis=1)

# --------------------------------------------------
# 5. Rename methane columns (keep all 3)
# --------------------------------------------------
data_frame = data_frame.rename(columns={
    "MM263": "methane_1",
    "MM264": "methane_2",
    "MM256": "methane_3"
})

# --------------------------------------------------
# 6. Keep final LSTM-ready structure
# --------------------------------------------------
data_frame = data_frame[
    [
        "timestamp",
        "methane_1", "methane_2", "methane_3",
        "temperature_avg",
        "humidity_avg"
    ]
]

# --------------------------------------------------
# 7. Sort & set timestamp index
# --------------------------------------------------
data_frame = data_frame.sort_values("timestamp")
data_frame = data_frame.set_index("timestamp")

# --------------------------------------------------
# 8. Handle missing values
# --------------------------------------------------
data_frame = data_frame.interpolate(method="time")

# ==================================================
# 9. Create RESAMPLED DATASETS
# ==================================================

# ---- Per Minute Data (original resolution) ----
per_minute_df = data_frame.resample("1T").mean()
per_minute_df.to_csv("methane_per_minute.csv")

# ---- Per 10 Minute Data ----
per_10min_df = data_frame.resample("10T").mean()
per_10min_df.to_csv("methane_per_10minute.csv")

# ---- Per Hour Data ----
per_hour_df = data_frame.resample("1H").mean()
per_hour_df.to_csv("methane_per_hour.csv")

# --------------------------------------------------
# 10. Final confirmation
# --------------------------------------------------
print("✅ All datasets created successfully!\n")

print("Per-minute dataset shape:", per_minute_df.shape)
print("Per-10-minute dataset shape:", per_10min_df.shape)
print("Per-hour dataset shape:", per_hour_df.shape)

print("\nFinal columns:")
print(per_hour_df.columns)
