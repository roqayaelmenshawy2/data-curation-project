import argparse
from pathlib import Path
import pandas as pd
import numpy as np

parser = argparse.ArgumentParser()
parser.add_argument("--input-dir", type=Path, default=Path("raw_data"))
parser.add_argument("--output-dir", type=Path, default=Path("cleaned_data"))
args = parser.parse_args()
args.output_dir.mkdir(parents=True, exist_ok=True)
path = args.input_dir / "Traffic_Crashes_People_2025_2026.csv"
columns = pd.read_csv(path, nrows=0).columns
zip_column = next(col for col in columns if col.upper() == "ZIPCODE")
df = pd.read_csv(path, low_memory=False, dtype={zip_column: "string"})
df.columns = df.columns.str.upper()


print("Duplicate PERSON_ID values:",
      df["PERSON_ID"].duplicated().sum())

print("\nPerson types:")
print(df["PERSON_TYPE"].value_counts(dropna=False))

print("\nInjury classifications:")
print(df["INJURY_CLASSIFICATION"].value_counts(dropna=False))


print("Age summary:")
print(df["AGE"].describe())

print("\nNegative ages:",
      (df["AGE"] < 0).sum())

print("\nAges over 110:",
      (df["AGE"] > 110).sum())

age_missing = pd.crosstab(
    df["PERSON_TYPE"],
    df["AGE"].isna(),
    normalize="index"
) * 100

age_missing.columns = ["Age Present (%)", "Age Missing (%)"]

print(age_missing.round(2))


columns = [
    "SEX",
    "SAFETY_EQUIPMENT",
    "AIRBAG_DEPLOYED",
    "EJECTION",
    "DRIVER_ACTION",
    "PHYSICAL_CONDITION"
]

for col in columns:
    print(f"\n--- {col} ---")
    print(df[col].value_counts(dropna=False))


for col in ["DRIVER_ACTION", "PHYSICAL_CONDITION"]:
    print(f"\n--- {col} ---")

    result = pd.crosstab(
        df["PERSON_TYPE"],
        df[col].isna(),
        normalize="index"
    ) * 100

    result.columns = ["Present (%)", "Missing (%)"]

    print(result.round(2))


for col in ["CITY", "STATE", "ZIPCODE"]:
    print(f"\n--- {col} ---")
    print(df[col].value_counts(dropna=False).head(15))

df["CRASH_DATE"] = pd.to_datetime(
    df["CRASH_DATE"],
    errors="coerce"
)

print("\nEarliest crash:", df["CRASH_DATE"].min())
print("Latest crash:", df["CRASH_DATE"].max())
print("Invalid dates:", df["CRASH_DATE"].isna().sum())

print("\nRecords by year:")
print(df["CRASH_DATE"].dt.year.value_counts().sort_index())


df_clean = df.copy()

df_clean["CITY"] = (
    df_clean["CITY"]
    .astype("string")
    .str.strip()
    .str.upper()
)

df_clean["CITY"] = df_clean["CITY"].replace({
    "CHGO": "CHICAGO"
})

df_clean["CITY"] = df_clean["CITY"].replace({
    "UNKNOWN": pd.NA,
    "": pd.NA
})

df_clean["STATE"] = (
    df_clean["STATE"]
    .astype("string")
    .str.strip()
    .str.upper()
)

df_clean["STATE"] = df_clean["STATE"].replace({
    "XX": pd.NA,
    "": pd.NA
})

print("Geographic cleaning complete!")

print("\nTop cities:")
print(df_clean["CITY"].value_counts().head(10))


df_clean["ZIPCODE"] = (
    df_clean["ZIPCODE"]
    .astype("string")
    .str.strip()
)

zip_valid = df_clean["ZIPCODE"].str.fullmatch(
    r"\d{5}(-\d{4})?",
    na=False
)

print("Valid ZIP format:", zip_valid.sum())
print("Missing ZIP:", df_clean["ZIPCODE"].isna().sum())

print("\nInvalid ZIP examples:")
print(
    df_clean.loc[
        df_clean["ZIPCODE"].notna() & ~zip_valid,
        "ZIPCODE"
    ].value_counts().head(15)
)


df_clean.loc[~zip_valid, "ZIPCODE"] = pd.NA

print("ZIP code cleaning complete!")

print("Missing ZIP codes:",
      df_clean["ZIPCODE"].isna().sum())

print("Remaining invalid ZIP codes:",
      (
          df_clean["ZIPCODE"].notna()
          & ~df_clean["ZIPCODE"].str.fullmatch(
              r"\d{5}(-\d{4})?",
              na=False
          )
      ).sum())

print("Dataset shape:", df_clean.shape)

print("FINAL DATA QUALITY CHECK")
print("------------------------")

print("Shape:", df_clean.shape)

print("Duplicate PERSON_ID:",
      df_clean["PERSON_ID"].duplicated().sum())

print("Missing crash dates:",
      df_clean["CRASH_DATE"].isna().sum())

print("Records outside selected date range:",
      (
          (df_clean["CRASH_DATE"] < "2026-03-01") |
          (df_clean["CRASH_DATE"] >= "2026-11-01")
      ).sum())

print("Earliest date:", df_clean["CRASH_DATE"].min())
print("Latest date:", df_clean["CRASH_DATE"].max())

print("Missing crash IDs:",
      df_clean["CRASH_RECORD_ID"].isna().sum())

print("Unique crash IDs:",
      df_clean["CRASH_RECORD_ID"].nunique())

print("Negative ages:",
      (df_clean["AGE"] < 0).sum())

print("Ages over 110:",
      (df_clean["AGE"] > 110).sum())

print("\nMissing values by column:")
print(
    df_clean.isna()
    .sum()
    .sort_values(ascending=False)
)

df_clean.to_csv(args.output_dir / "Traffic_Crashes_People_Cleaned_Mar_Oct_2026.csv", index=False)
