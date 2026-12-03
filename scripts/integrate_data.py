
import argparse
from pathlib import Path
import pandas as pd


def integrate(input_dir, output_dir):
    input_dir = Path(input_dir)
    output_dir = Path(output_dir)

    crashes = pd.read_csv(
        input_dir / "Crashes_Cleaned_Mar_Oct_2026.csv",
        low_memory=False
    )

    people = pd.read_csv(
        input_dir / "Traffic_Crashes_People_Cleaned_Mar_Oct_2026.csv",
        low_memory=False
    )

    vehicles = pd.read_csv(
        input_dir / "Traffic_Crashes_Vehicles_Cleaned_Mar_Oct_2026.csv",
        low_memory=False
    )

    crash_ids = set(crashes["CRASH_RECORD_ID"].dropna())
    people_ids = set(people["CRASH_RECORD_ID"].dropna())
    vehicle_ids = set(vehicles["CRASH_RECORD_ID"].dropna())

    print("Crashes matching People:", len(crash_ids & people_ids))
    print("Crashes matching Vehicles:", len(crash_ids & vehicle_ids))
    print("Crashes present in all three:",
          len(crash_ids & people_ids & vehicle_ids))

    people["INJURED"] = people["INJURY_CLASSIFICATION"].isin([
        "NONINCAPACITATING INJURY",
        "REPORTED, NOT EVIDENT",
        "INCAPACITATING INJURY",
        "FATAL"
    ]).astype(int)

    people["FATAL_INJURY"] = (
        people["INJURY_CLASSIFICATION"] == "FATAL"
    ).astype(int)

    people["IS_DRIVER"] = (
        people["PERSON_TYPE"] == "DRIVER"
    ).astype(int)

    people_summary = people.groupby("CRASH_RECORD_ID").agg(
        TOTAL_PEOPLE=("PERSON_ID", "count"),
        TOTAL_DRIVERS=("IS_DRIVER", "sum"),
        AVERAGE_PERSON_AGE=("AGE", "mean"),
        TOTAL_INJURED_PEOPLE=("INJURED", "sum"),
        TOTAL_FATAL_INJURIES=("FATAL_INJURY", "sum"),
        KNOWN_INJURY_RECORDS=("INJURY_CLASSIFICATION", "count")
    ).reset_index()

    drivers = people[people["PERSON_TYPE"] == "DRIVER"]

    driver_summary = drivers.groupby("CRASH_RECORD_ID").agg(
        AVERAGE_DRIVER_AGE=("AGE", "mean"),
        YOUNGEST_DRIVER_AGE=("AGE", "min"),
        OLDEST_DRIVER_AGE=("AGE", "max"),
        MOST_COMMON_DRIVER_ACTION=(
            "DRIVER_ACTION",
            lambda x: x.mode().iloc[0] if not x.mode().empty else None
        )
    ).reset_index()

    vehicle_summary = vehicles.groupby("CRASH_RECORD_ID").agg(
        TOTAL_UNITS=("CRASH_UNIT_ID", "count"),
        TOTAL_IDENTIFIED_VEHICLES=("VEHICLE_ID", "count"),
        AVERAGE_VEHICLE_YEAR=("VEHICLE_YEAR", "mean"),
        TOTAL_OCCUPANTS=("OCCUPANT_CNT", lambda x: x.sum(min_count=1)),
        MOST_COMMON_VEHICLE_TYPE=(
            "VEHICLE_TYPE",
            lambda x: x.mode().iloc[0] if not x.mode().empty else None
        )
    ).reset_index()

    integrated_df = crashes.merge(
        people_summary,
        on="CRASH_RECORD_ID",
        how="left",
        validate="one_to_one"
    )

    integrated_df = integrated_df.merge(
        driver_summary,
        on="CRASH_RECORD_ID",
        how="left",
        validate="one_to_one"
    )

    integrated_df = integrated_df.merge(
        vehicle_summary,
        on="CRASH_RECORD_ID",
        how="left",
        validate="one_to_one"
    )

    print("Final shape:", integrated_df.shape)
    print("Duplicate rows:", integrated_df.duplicated().sum())
    print("Duplicate crash IDs:",
          integrated_df["CRASH_RECORD_ID"].duplicated().sum())
    print("Missing crash IDs:",
          integrated_df["CRASH_RECORD_ID"].isna().sum())
    print("Crashes without People data:",
          integrated_df["TOTAL_PEOPLE"].isna().sum())
    print("Crashes without Vehicle data:",
          integrated_df["TOTAL_UNITS"].isna().sum())
    print("Crashes without Driver records:",
          len(crash_ids - set(driver_summary["CRASH_RECORD_ID"])))
    print("Original crash records preserved:",
          len(integrated_df) == len(crashes))

    missing_summary = pd.DataFrame({
        "Missing Count": integrated_df.isna().sum(),
        "Missing Percentage": (
            integrated_df.isna().mean() * 100
        ).round(2)
    }).sort_values("Missing Percentage", ascending=False)

    unit_check = integrated_df.dropna(
        subset=["NUM_UNITS", "TOTAL_UNITS"]
    )

    print("Inconsistent unit counts:",
          (unit_check["NUM_UNITS"] !=
           unit_check["TOTAL_UNITS"]).sum())

    injury_check = integrated_df.dropna(
        subset=["INJURIES_TOTAL", "TOTAL_INJURED_PEOPLE"]
    )

    print("Inconsistent injury counts:",
          (injury_check["INJURIES_TOTAL"] !=
           injury_check["TOTAL_INJURED_PEOPLE"]).sum())

    print("Crashes compared for injuries:", len(injury_check))

    dates = pd.to_datetime(
        integrated_df["CRASH_DATE"],
        errors="coerce"
    )

    print("Earliest date:", dates.min())
    print("Latest date:", dates.max())
    print("Invalid dates:", dates.isna().sum())
    print("Records outside date range:",
          ((dates < "2026-03-01") |
           (dates >= "2026-11-01")).sum())

    output_dir.mkdir(parents=True, exist_ok=True)

    integrated_df.to_csv(
        output_dir / "Traffic_Crashes_Integrated_Mar_Oct_2026.csv",
        index=False
    )

    missing_summary.to_csv(
        output_dir / "Integration_Data_Quality.csv"
    )

    print("Integration complete.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input-dir", type=Path, default=Path.cwd())
    parser.add_argument("--output-dir", type=Path, default=None)
    args = parser.parse_args()

    integrate(args.input_dir, args.output_dir or args.input_dir)
