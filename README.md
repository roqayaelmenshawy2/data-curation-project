# data-curation-project
Suha Khan
Chris Geier 
Roqaya Elmenshawy
Stephanie Li

Data Acquisition and Storage

The three raw datasets were acquired from the Chicago Data Portal and cover March 1 through October 31, 2026. The raw CSV files are stored on Box due to their combined file size.

Download Raw Datasets: https://uofi.box.com/s/gnv46ken84j1y1oecbf3112akzv1tsnm

- Crashes: 76,441 records
- People: 167,374 records
- Vehicles: 155,584 records
- Total: 399,399 records

The ZIP file contains all three raw CSV files. Once downloaded, the files should be extracted into the raw_data folder in the project directory.

## Data Integration

The Crashes, People, and Vehicles datasets were integrated using CRASH_RECORD_ID. The People and Vehicles datasets were aggregated to the crash level before performing left joins to preserve all original crash records and prevent duplicate records. The integrated dataset contains 76,441 rows and 64 columns covering March 1 through October 31, 2026.

### Running the Integration
Install pandas and place the three cleaned CSV files in the input directory. From the repository root, run:

```bash
python scripts/integrate_data.py --input-dir . --output-dir output
```

### Integration Results

- 76,441 original crash records preserved
- 76,286 crashes matched across all three datasets
- 0 duplicate crash IDs
- 0 missing crash IDs
- 155 crashes without People records
- 0 crashes without Vehicle records
- 355 crashes without Driver records
- 1 inconsistent vehicle unit count
- 0 inconsistent injury counts among compared records

### Output Files

- Traffic_Crashes_Integrated_Mar_Oct_2026.csv
- Integration_Data_Quality.csv
The integration script was tested locally, and its outputs were verified against the original integration results.
