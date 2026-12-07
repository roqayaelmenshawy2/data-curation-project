import argparse
from pathlib import Path
import pandas as pd
import numpy as np

parser = argparse.ArgumentParser()
parser.add_argument("--input-dir", type=Path, default=Path("raw_data"))
parser.add_argument("--output-dir", type=Path, default=Path("cleaned_data"))
args = parser.parse_args()
args.output_dir.mkdir(parents=True, exist_ok=True)
df = pd.read_csv(args.input_dir / "Traffic_Crashes_Crashes_2025_2026.csv", low_memory=False)


df["crash_date"] = pd.to_datetime(
    df["crash_date"],
    errors="coerce"
)

print("Records by year:")
print(df["crash_date"].dt.year.value_counts().sort_index())

print("\nEarliest crash:", df["crash_date"].min())
print("Latest crash:", df["crash_date"].max())

print("\nInvalid dates:", df["crash_date"].isna().sum())


df_clean = df.copy()

df_clean.columns = df_clean.columns.str.upper()

print("Column names standardized!")
print(df_clean.columns.tolist())

print("\nDataset shape:", df_clean.shape)


print("Dataset shape:", df_clean.shape)

print("\nMissing values by column:")
print(
    df_clean.isnull()
    .sum()
    .sort_values(ascending=False)
    .to_string()
)

print("\nDuplicate rows:",
      df_clean.duplicated().sum())

print("\nDuplicate CRASH_RECORD_ID:",
      df_clean["CRASH_RECORD_ID"].duplicated().sum())

print("\nMissing CRASH_RECORD_ID:",
      df_clean["CRASH_RECORD_ID"].isna().sum())

print("\nData types:")
print(df_clean.dtypes.to_string())


numeric_cols = [
    "POSTED_SPEED_LIMIT",
    "NUM_UNITS",
    "INJURIES_TOTAL",
    "INJURIES_FATAL",
    "CRASH_HOUR",
    "CRASH_MONTH",
    "CRASH_DAY_OF_WEEK",
    "LATITUDE",
    "LONGITUDE"
]

print("NUMERIC COLUMN SUMMARY:")
print(df_clean[numeric_cols].describe().to_string())

print("\nSUSPICIOUS VALUES:")

print("Speed limits below 0:",
      (df_clean["POSTED_SPEED_LIMIT"] < 0).sum())

print("Speed limits above 80:",
      (df_clean["POSTED_SPEED_LIMIT"] > 80).sum())

print("Speed limits equal to 0:",
      (df_clean["POSTED_SPEED_LIMIT"] == 0).sum())

print("Number of units below 1:",
      (df_clean["NUM_UNITS"] < 1).sum())

print("Negative injury counts:",
      (df_clean["INJURIES_TOTAL"] < 0).sum())

print("Crash hours outside 0-23:",
      (~df_clean["CRASH_HOUR"].between(0, 23)).sum())

print("Crash months outside 1-12:",
      (~df_clean["CRASH_MONTH"].between(1, 12)).sum())

print("Crash days outside 1-7:",
      (~df_clean["CRASH_DAY_OF_WEEK"].between(1, 7)).sum())

print("\nMissing coordinates:",
      df_clean["LATITUDE"].isna().sum())


print("SPEED LIMIT DISTRIBUTION:")
print(
    df_clean["POSTED_SPEED_LIMIT"]
    .value_counts()
    .sort_index()
)

print("\nZERO COORDINATES:")

print("Latitude = 0:",
      (df_clean["LATITUDE"] == 0).sum())

print("Longitude = 0:",
      (df_clean["LONGITUDE"] == 0).sum())

print("Both coordinates = 0:",
      (
          (df_clean["LATITUDE"] == 0) &
          (df_clean["LONGITUDE"] == 0)
      ).sum())

print("\nSUSPICIOUS COORDINATES:")

invalid_coords = (
    df_clean["LATITUDE"].notna() &
    df_clean["LONGITUDE"].notna() &
    (
        ~df_clean["LATITUDE"].between(41.6, 42.1) |
        ~df_clean["LONGITUDE"].between(-88.0, -87.5)
    )
)

print("Coordinates outside Chicago-area bounds:",
      invalid_coords.sum())

print(
    df_clean.loc[
        invalid_coords,
        ["CRASH_RECORD_ID", "LATITUDE", "LONGITUDE"]
    ].head(10)
)



invalid_coords = (
    (df_clean["LATITUDE"] == 0) &
    (df_clean["LONGITUDE"] == 0)
)

print("Invalid coordinates found:", invalid_coords.sum())

df_clean.loc[
    invalid_coords,
    ["LATITUDE", "LONGITUDE", "LOCATION"]
] = np.nan

zero_speed = df_clean["POSTED_SPEED_LIMIT"] == 0

print("Zero speed limits found:", zero_speed.sum())

df_clean.loc[
    zero_speed,
    "POSTED_SPEED_LIMIT"
] = np.nan

print("\nRemaining zero coordinates:",
      (
          (df_clean["LATITUDE"] == 0) &
          (df_clean["LONGITUDE"] == 0)
      ).sum())

print("Remaining zero speed limits:",
      (df_clean["POSTED_SPEED_LIMIT"] == 0).sum())

print("\nMissing coordinates:",
      df_clean["LATITUDE"].isna().sum())

print("Missing speed limits:",
      df_clean["POSTED_SPEED_LIMIT"].isna().sum())

print("\nDataset shape:", df_clean.shape)


columns_to_check = [
    "WEATHER_CONDITION",
    "LIGHTING_CONDITION",
    "ROADWAY_SURFACE_COND",
    "ROAD_DEFECT",
    "TRAFFIC_CONTROL_DEVICE",
    "DEVICE_CONDITION",
    "FIRST_CRASH_TYPE",
    "CRASH_TYPE",
    "PRIM_CONTRIBUTORY_CAUSE",
    "SEC_CONTRIBUTORY_CAUSE",
    "REPORT_TYPE",
    "DAMAGE"
]

for col in columns_to_check:
    print(f"\n===== {col} =====")
    print("Unique values:", df_clean[col].nunique())
    print(
        df_clean[col]
        .value_counts(dropna=False)
        .head(15)
    )


categorical_cols = df_clean.select_dtypes(
    include=["object", "string"]
).columns.difference([
    "CRASH_RECORD_ID",
    "LOCATION",
    "DATE_POLICE_NOTIFIED"
])

for col in categorical_cols:
    df_clean[col] = (
        df_clean[col]
        .astype("string")
        .str.strip()
        .str.upper()
        .replace("", pd.NA)
    )

print("Categorical formatting complete!")

print("\nDataset shape:", df_clean.shape)

print("\nMissing REPORT_TYPE:",
      df_clean["REPORT_TYPE"].isna().sum())

print("\nDuplicate CRASH_RECORD_ID:",
      df_clean["CRASH_RECORD_ID"].duplicated().sum())


df_clean["DATE_POLICE_NOTIFIED"] = pd.to_datetime(
    df_clean["DATE_POLICE_NOTIFIED"],
    errors="coerce"
)

print("POLICE NOTIFICATION DATES")

print("Missing/invalid notification dates:",
      df_clean["DATE_POLICE_NOTIFIED"].isna().sum())

print("Notifications before crash:",
      (
          df_clean["DATE_POLICE_NOTIFIED"] <
          df_clean["CRASH_DATE"]
      ).sum())

print("\nINJURY COUNT VALIDATION")

injury_cols = [
    "INJURIES_FATAL",
    "INJURIES_INCAPACITATING",
    "INJURIES_NON_INCAPACITATING",
    "INJURIES_REPORTED_NOT_EVIDENT"
]

complete = df_clean[
    ["INJURIES_TOTAL"] + injury_cols
].notna().all(axis=1)

injury_sum = df_clean.loc[
    complete, injury_cols
].sum(axis=1)

mismatches = (
    injury_sum !=
    df_clean.loc[complete, "INJURIES_TOTAL"]
)

print("Records with complete injury data:",
      complete.sum())

print("Injury total mismatches:",
      mismatches.sum())

print("\nDataset shape:", df_clean.shape)

df_clean.to_csv(args.output_dir / "Crashes_Cleaned_Mar_Oct_2026.csv", index=False)
