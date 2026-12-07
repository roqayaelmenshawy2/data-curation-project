RAW = [f"raw_data/Traffic_Crashes_{name}_2025_2026.csv" for name in ["Crashes", "People", "Vehicles"]]
CLEAN = ["cleaned_data/Crashes_Cleaned_Mar_Oct_2026.csv", "cleaned_data/Traffic_Crashes_People_Cleaned_Mar_Oct_2026.csv", "cleaned_data/Traffic_Crashes_Vehicles_Cleaned_Mar_Oct_2026.csv"]
INTEGRATED = "output/Traffic_Crashes_Integrated_Mar_Oct_2026.csv"
GROUPS = ["road_surface", "weather", "lighting", "vehicle_type", "driver_age", "driver_action"]

rule all:
    input:
        INTEGRATED, "output/Integration_Data_Quality.csv", "output/injury_summary.csv", expand("output/{group}.csv", group=GROUPS), expand("output/{group}.png", group=GROUPS)

rule download:
    input: "scripts/download_data.py", "checksums.txt"
    output: RAW
    shell: "python scripts/download_data.py"

rule clean_crashes:
    input: RAW[0], "scripts/clean_crashes.py"
    output: CLEAN[0]
    shell: "python scripts/clean_crashes.py --input-dir raw_data --output-dir cleaned_data"

rule clean_people:
    input: RAW[1], "scripts/clean_people.py"
    output: CLEAN[1]
    shell: "python scripts/clean_people.py --input-dir raw_data --output-dir cleaned_data"

rule clean_vehicles:
    input: RAW[2], "scripts/clean_vehicles.py"
    output: CLEAN[2]
    shell: "python scripts/clean_vehicles.py --input-dir raw_data --output-dir cleaned_data"

rule integrate:
    input: CLEAN, "scripts/integrate_data.py"
    output: INTEGRATED, "output/Integration_Data_Quality.csv"
    shell: "python scripts/integrate_data.py --input-dir cleaned_data --output-dir output"

rule analyze:
    input: INTEGRATED, "scripts/analyze_data.py"
    output: "output/injury_summary.csv", expand("output/{group}.csv", group=GROUPS), expand("output/{group}.png", group=GROUPS)
    shell: "python scripts/analyze_data.py"
