import argparse
from pathlib import Path
import pandas as pd
import numpy as np

parser = argparse.ArgumentParser()
parser.add_argument("--input-dir", type=Path, default=Path("raw_data"))
parser.add_argument("--output-dir", type=Path, default=Path("cleaned_data"))
args = parser.parse_args()
args.output_dir.mkdir(parents=True, exist_ok=True)
df = pd.read_csv(args.input_dir / "Traffic_Crashes_Vehicles_2025_2026.csv", low_memory=False)

df["crash_date"] = pd.to_datetime(
    df["crash_date"],
    errors="coerce"
)

print("Total records:", len(df))
print("Earliest date:", df["crash_date"].min())
print("Latest date:", df["crash_date"].max())
print("Invalid dates:", df["crash_date"].isna().sum())
print("Missing crash IDs:", df["crash_record_id"].isna().sum())
print("Duplicate crash unit IDs:", df["crash_unit_id"].duplicated().sum())
print("Unique crash IDs:", df["crash_record_id"].nunique())


print("Dataset shape:", df.shape)

print("\nMissing values by column:")
print(df.isnull().sum().sort_values(ascending=False).to_string())

print("\nDuplicate rows:", df.duplicated().sum())

print("\nDuplicate CRASH_UNIT_ID:",
      df["crash_unit_id"].duplicated().sum())

print("\nDuplicate VEHICLE_ID (non-missing):",
      df.loc[
          df["vehicle_id"].notna(),
          "vehicle_id"
      ].duplicated().sum())

print("\nData types:")
print(df.dtypes.to_string())


print("UNIT TYPES:")
print(df["unit_type"].value_counts(dropna=False))

print("\nMISSING VEHICLE IDs BY UNIT TYPE:")

result = pd.crosstab(
    df["unit_type"].fillna("MISSING"),
    df["vehicle_id"].isna(),
    normalize="index"
) * 100

result.columns = [
    "Vehicle ID Present (%)",
    "Vehicle ID Missing (%)"
]

print(result.round(2))


df_clean = df.copy()

df_clean.columns = df_clean.columns.str.upper()

print("Column names standardized!")
print(df_clean.columns.tolist())


print("UNIT TYPES:")
print(df_clean["UNIT_TYPE"].value_counts(dropna=False))

print("\nMISSING VEHICLE IDs BY UNIT TYPE:")

result = pd.crosstab(
    df_clean["UNIT_TYPE"].fillna("MISSING"),
    df_clean["VEHICLE_ID"].isna(),
    normalize="index"
) * 100

result.columns = [
    "Vehicle ID Present (%)",
    "Vehicle ID Missing (%)"
]

print(result.round(2))


print("VEHICLE YEAR SUMMARY:")
print(df_clean["VEHICLE_YEAR"].describe())

print("\nVehicle years before 1900:",
      (df_clean["VEHICLE_YEAR"] < 1900).sum())

print("\nVehicle years after 2027:",
      (df_clean["VEHICLE_YEAR"] > 2027).sum())

print("\nMost common vehicle years:")
print(df_clean["VEHICLE_YEAR"].value_counts(dropna=False).head(15))


print("Vehicle years greater than 2027:")

print(
    df_clean.loc[
        df_clean["VEHICLE_YEAR"] > 2027,
        "VEHICLE_YEAR"
    ].value_counts().sort_index()
)

print("\nVehicle years equal to 1900:")
print((df_clean["VEHICLE_YEAR"] == 1900).sum())



invalid_years = (
    (df_clean["VEHICLE_YEAR"] <= 1900) |
    (df_clean["VEHICLE_YEAR"] > 2027)
)
print("Invalid/placeholder years found:", invalid_years.sum())

df_clean.loc[invalid_years, "VEHICLE_YEAR"] = np.nan

print("\nRemaining years after 2027:",
      (df_clean["VEHICLE_YEAR"] > 2027).sum())

print("Remaining years equal to 1900:",
      (df_clean["VEHICLE_YEAR"] == 1900).sum())

print("Total missing vehicle years:",
      df_clean["VEHICLE_YEAR"].isna().sum())

print("\nDataset shape:", df_clean.shape)


columns_to_check = [
    "MAKE",
    "MODEL",
    "VEHICLE_TYPE",
    "VEHICLE_USE",
    "VEHICLE_DEFECT",
    "TRAVEL_DIRECTION",
    "MANEUVER",
    "LIC_PLATE_STATE"
]

for col in columns_to_check:
    print(f"\n===== {col} =====")
    print("Unique values:", df_clean[col].nunique())
    print(df_clean[col].value_counts(dropna=False).head(15))


categorical_cols = df_clean.select_dtypes(
    include=["object", "string"]
).columns.difference(["CRASH_RECORD_ID"])

for col in categorical_cols:
    df_clean[col] = df_clean[col].astype("string").str.strip().str.upper()
    df_clean[col] = df_clean[col].replace("", pd.NA)

df_clean["LIC_PLATE_STATE"] = (
    df_clean["LIC_PLATE_STATE"].replace("XX", pd.NA)
)

print("Remaining XX values:",
      (df_clean["LIC_PLATE_STATE"] == "XX").sum())

print("\nMissing license plate states:",
      df_clean["LIC_PLATE_STATE"].isna().sum())

print("\nDataset shape:", df_clean.shape)

print("FINAL VALIDATION")

print("\nDataset shape:", df_clean.shape)

print("Duplicate rows:",
      df_clean.duplicated().sum())

print("Duplicate CRASH_UNIT_ID:",
      df_clean["CRASH_UNIT_ID"].duplicated().sum())

print("Duplicate non-missing VEHICLE_ID:",
      df_clean.loc[
          df_clean["VEHICLE_ID"].notna(),
          "VEHICLE_ID"
      ].duplicated().sum())

print("Missing CRASH_RECORD_ID:",
      df_clean["CRASH_RECORD_ID"].isna().sum())

print("Missing CRASH_DATE:",
      df_clean["CRASH_DATE"].isna().sum())

print("Records outside selected date range:",
      (
          (df_clean["CRASH_DATE"] < "2026-03-01") |
          (df_clean["CRASH_DATE"] >= "2026-11-01")
      ).sum())

print("Earliest date:", df_clean["CRASH_DATE"].min())
print("Latest date:", df_clean["CRASH_DATE"].max())

print("Unique crash IDs:",
      df_clean["CRASH_RECORD_ID"].nunique())

print("Invalid vehicle years:",
      (
          (df_clean["VEHICLE_YEAR"] <= 1900) |
          (df_clean["VEHICLE_YEAR"] > 2027)
      ).sum())

df_clean.to_csv(args.output_dir / "Traffic_Crashes_Vehicles_Cleaned_Mar_Oct_2026.csv", index=False)
