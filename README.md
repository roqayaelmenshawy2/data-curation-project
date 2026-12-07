# Factors Associated with Traffic Crash Severity in Chicago

## Contributors

- Suha Khan 
- Chris Geier
- Roqaya Elmenshawy
- Stephanie Li

## Individual Contributions

### Roqaya Elmenshawy

I contributed to data acquisition, data organization, quality assessment, and project documentation. For the final project, I developed the Snakemake workflow, prepared the software dependencies, created the metadata and data dictionary, and added the analysis script. I tested the complete workflow from a fresh GitHub clone, verified the SHA-256 checksums, and compared the generated results with our findings. I also organized the output files, uploaded the integrated dataset to Box, formatted the final README, and coordinated the final project submission.

### Suha Khan
I found the datasets, cleaned the 3 datasets, and integrated them. I also performed a quality assessment on the data. I I retrieved the three datasets using a consistent date range, prepared and tested the individual cleaning scripts, and developed the integration notebook and Python script. I also performed post-integration quality checks and organized the raw datasets on Box. I prepared the Summary, Data Profile, Data Quality, Data Cleaning, Future Work, and Challenges sections of the project report.

### Chris Geier

I helped select our new project topic after we changed datasets and contributed to the status report. For the final project, I wrote the Reproducing and References sections of the report. I checked them against the repository, the Snakemake workflow, and the course requirements, so that the commands, file names, software versions, and data sources matched. I also corrected and updated parts of the README. I tested the workflow from a fresh clone on my own computer and resolved the setup problems that came up. / I reviewed the data quality and cleaning sections of the report. / I helped prepare the final submission.

## Summary

For our project, we wanted to understand how road conditions, environmental factors, vehicle characteristics, and driver characteristics are associated with traffic crash severity in Chicago. Traffic crashes are a major public safety concern, and understanding the factors associated with injuries can provide useful information for transportation planning and road safety improvements.

**Research question:** How are road conditions, weather, lighting, vehicle characteristics, and driver characteristics associated with injury severity in reported Chicago traffic crashes?

To answer this question, we chose three publicly available datasets from the Chicago Data Portal: Traffic Crashes – Crashes, Traffic Crashes – People, and Traffic Crashes – Vehicles. Each dataset provides different information about the same traffic incidents. The Crashes dataset describes crash circumstances and environmental conditions, the People dataset provides information about individuals and their injuries, and the Vehicles dataset describes the units involved in each crash. Combining these datasets allows us to examine relationships that would be difficult to study using a single dataset.

The project focuses on traffic crashes reported between March 1 and October 31, 2026. Data was collected programmatically through the Chicago Data Portal API using batches of 50,000 records. The three datasets contained a combined total of 399,399 records. Copies of the raw datasets were preserved on Box to support accessibility and reproducibility.

Before integration, each dataset underwent a quality assessment covering accuracy, completeness, timeliness, and consistency. Several issues were identified, including invalid vehicle years, inconsistent geographic information, invalid ZIP codes, zero speed limits, and missing values. Cleaning operations were performed using Python and Pandas to address these issues while preserving the original observations. Invalid values were replaced with missing values when accurate replacements could not be determined.

The datasets were integrated using the shared CRASH_RECORD_ID field. Because the People and Vehicles datasets contained multiple records associated with individual crashes, both datasets were aggregated to the crash level before integration. Left joins were then performed to preserve all records from the Crashes dataset.

The resulting integrated dataset contains 76,441 records and 64 columns. Of these records, 76,286 were successfully matched across all three datasets. No duplicate or missing crash identifiers were identified. However, 155 crashes lacked corresponding People records, and one crash contained an inconsistent vehicle unit count. These limitations were documented rather than corrected without sufficient evidence.

The project follows a data lifecycle approach involving acquisition, quality assessment, cleaning, integration, analysis, preservation, and documentation. Each stage builds upon the previous stage to improve the usability and reliability of the data. Preserving raw datasets and documenting transformations also helps other researchers understand how the integrated dataset was produced.

One of our main findings was that injury involvement varied across the conditions recorded in the data. Among the 76,286 crashes with known injury totals, 13,487 involved at least one injury, or 17.68%. Wet roads and rainy weather had higher injury percentages than dry roads and clear weather. Crashes categorized under motorcycles also had a higher injury percentage than those categorized under passenger vehicles. These comparisons are useful for understanding the reported crashes, but they do not tell us how likely someone is to crash in the first place.

We also learned that missing information is not always a data entry mistake. Some fields are only relevant to certain people or vehicle types. By keeping these records and documenting why values were missing, we were able to preserve the original population of reported crashes. This was especially important when comparing injury outcomes across groups.

## Data Profile

Our project uses three publicly available datasets from the Chicago Data Portal to examine the relationship between traffic crash severity and factors such as road conditions, weather, vehicle characteristics, and driver characteristics. The three datasets provide different levels of information about traffic crashes in Chicago. To ensure consistency across the datasets, we selected records from March 1 through October 31, 2026.

### Traffic Crashes – Crashes

The Crashes dataset contains information about individual traffic crashes reported in Chicago. The cleaned dataset contains 76,441 records and 49 columns, with each row representing a separate crash.

The dataset includes information such as crash dates, weather conditions, lighting conditions, road surface conditions, traffic control devices, crash types, and injury counts. These variables allow us to examine the environmental and roadway conditions associated with different levels of crash severity.

The primary identifier is CRASH_RECORD_ID, which uniquely identifies each crash and allows the dataset to be connected to the People and Vehicles datasets.

### Traffic Crashes – People

The People dataset contains information about individuals involved in reported traffic crashes. The cleaned dataset contains 167,374 records and 29 columns.

The dataset provides information about individuals' ages, person types, injury classifications, and driver actions. These characteristics allow us to examine how individual and driver-related factors are associated with crash severity.

Unlike the Crashes dataset, multiple records in the People dataset can share the same CRASH_RECORD_ID because a single crash may involve several individuals. Therefore, the People dataset was aggregated to the crash level before integration.

### Traffic Crashes – Vehicles

The Vehicles dataset contains information about units involved in reported traffic crashes. The cleaned dataset contains 155,584 records and 71 columns.

Relevant variables include vehicle type, vehicle year, unit type, and the number of occupants. These variables provide additional information about the vehicles involved in crashes and support the examination of vehicle characteristics in relation to crash severity.

Similar to the People dataset, multiple records may share the same CRASH_RECORD_ID. Aggregation was necessary to combine vehicle information without creating duplicate crash records.

### Data Organization and Storage

All three datasets are organized as CSV files. This tabular format allows the data to be processed using Python and Pandas. Although the datasets are stored separately, their shared crash identifier creates a relational structure that supports integration.

The raw datasets contain a combined total of 399,399 records and are stored in a compressed ZIP file on Box due to their file sizes.

Raw datasets: [Box archive](https://uofi.box.com/s/2jcjhefa5sg234kzdbxh44dfb8nuuhnt). The [download script](scripts/download_data.py) retrieves the archive, extracts the CSVs into `raw_data/`, and compares their SHA-256 hashes with [checksums.txt](checksums.txt). 

After cleaning and integration, the final dataset contains 76,441 rows and 64 columns. Each row represents one crash and includes information from the three original datasets.

The project separates raw, cleaned, and integrated data to support transparency and reproducibility.

The final integrated dataset is available on [Box](https://uofi.box.com/s/63mr87cpnixhr5rib1qv4ye0f5stntto). Due to GitHub's browser upload size limit, we stored a downloadable copy on Box. The dataset can also be reproduced automatically using our Snakemake workflow, which saves the file as `output/Traffic_Crashes_Integrated_Mar_Oct_2026.csv`.

| Dataset | Raw file (generated under `raw_data/`) | Cleaned file (generated under `cleaned_data/`) | Processing script |
| --- | --- | --- | --- |
| Crashes | `Traffic_Crashes_Crashes_2025_2026.csv` | `Crashes_Cleaned_Mar_Oct_2026.csv` | [clean_crashes.py](scripts/clean_crashes.py) |
| People | `Traffic_Crashes_People_2025_2026.csv` | `Traffic_Crashes_People_Cleaned_Mar_Oct_2026.csv` | [clean_people.py](scripts/clean_people.py) |
| Vehicles | `Traffic_Crashes_Vehicles_2025_2026.csv` | `Traffic_Crashes_Vehicles_Cleaned_Mar_Oct_2026.csv` | [clean_vehicles.py](scripts/clean_vehicles.py) |

The raw filenames contain `2025_2026`, but the records used in this project cover March through October 2026. The [integration script](scripts/integrate_data.py) generates `output/Traffic_Crashes_Integrated_Mar_Oct_2026.csv` and [Integration_Data_Quality.csv](output/Integration_Data_Quality.csv). We also provide a [data dictionary](data_dictionary.md), [machine-readable metadata](metadata.json), and [software dependencies](requirements.txt).

The original exploratory notebooks are [Crashes](notebooks/Traffic%20Crashes%20-%20Crashes.ipynb), [People](notebooks/Traffic%20Crashes%20-%20People.ipynb), [Vehicles](notebooks/Traffic%20Crashes%20-%20Vehicle.ipynb), and [Integration](notebooks/Data_Integration.ipynb). This organization allows users to understand how the original data was transformed throughout the data curation process.

### Ethical and Legal Considerations

Although the datasets are publicly available, responsible data handling remains important because the records describe real individuals and traffic incidents. Our analysis focuses on general patterns and aggregated crash characteristics rather than identifying specific individuals.

The datasets may also contain reporting errors, missing information, and inconsistencies. Therefore, the results should be interpreted as patterns within reported traffic crashes rather than definitive evidence of causal relationships. The applicable Chicago Data Portal terms of use must also be followed when distributing and using the data.

### Licensing

The original software and scripts developed for this project are licensed under the [MIT License](LICENSE). The source datasets remain subject to the City of Chicago Data Portal Terms of Use. The MIT License applies to our project code, not the original datasets.

## Data Quality

Data quality assessment was an important part of our project because the three datasets were collected and organized at different levels. Before combining the datasets, we examined their structure, shared identifiers, date ranges, and missing information to determine whether integration was feasible. After integration, we performed additional checks to evaluate the quality of the resulting dataset. Our assessment focused on four dimensions: accuracy, completeness, timeliness, and consistency.

### Accuracy

Before cleaning, we checked whether values were plausible. The Crashes data had 116 zero speed limits and seven coordinate pairs at zero. The People data had no ages below zero or above 110, but 113 nonmissing ZIP codes had invalid formats. The Vehicles data had 103 manufacturing years after 2027 and 45 values of 1900 that we treated as suspected placeholders. These checks help identify likely errors but do not independently verify the police reports.

Accuracy refers to how correctly the data represents the events and characteristics being recorded. Because the datasets contain information about the same traffic crashes, we were able to compare related variables across the different sources.

After integration, we compared the number of units reported in the Crashes dataset with the number of corresponding unit records in the Vehicles dataset. We identified one crash with an inconsistent unit count. The Crashes dataset reported three units, while the Vehicles dataset contained five associated unit records.

Rather than removing the crash or changing its reported values without supporting evidence, we retained the record and documented the inconsistency.

We also compared injury counts between the Crashes and People datasets. Among the 76,286 crash records that could be compared, no inconsistent injury counts were identified. This provides evidence that the injury information is consistent across the two sources. However, agreement between datasets does not independently establish that the original information was recorded accurately.

### Completeness

Before integration, we checked missing values in each dataset. For example, 47,452 People records lacked age, 25,761 Vehicles records lacked manufacturing year, and 155 Crashes records lacked injury totals. Some missing values were expected: driver action is not applicable to passengers, and motor vehicle identifiers are not applicable to pedestrians.

Completeness refers to whether the necessary records and values are available for analysis. We examined completeness at both the record and variable levels.

The Crashes dataset contained 76,441 unique crash identifiers. The People dataset contained records associated with 76,286 unique crashes, while the Vehicles dataset contained records associated with all 76,441 crashes.

Following integration, 155 crashes did not have corresponding People records, and 355 crashes did not have corresponding driver records. However, all crashes had corresponding Vehicles records.

We also examined missing values within the integrated dataset. Approximately 20.24% of records had missing average driver age values, while approximately 3.73% had missing average vehicle year values. Additionally, approximately 0.20% had missing aggregated injury information from the People dataset.

Missing values were preserved when the original information was unavailable. Replacing these values with unsupported estimates could introduce additional inaccuracies and affect the analysis.

Left joins were used during integration to ensure that crashes with incomplete People or driver information were not unnecessarily removed.

### Timeliness

Timeliness refers to whether data is sufficiently current and relevant to the intended analysis. One of the initial challenges was that the three datasets covered different date ranges, resulting in no matching crash identifiers. To address this issue, we retrieved all three datasets using the same date range, from March 1 through October 31, 2026.

After integration, we checked the crash dates to confirm that all records were within the selected period. No invalid dates or records outside the specified date range were identified in the integrated dataset. Using a consistent time period improved the feasibility of integration and ensured that the datasets represented the same general reporting period. Because the Chicago Data Portal is updated over time, records may be added or corrected after acquisition. Preserving a fixed copy of the raw datasets on Box helps reduce the effect of future source updates on project reproducibility.

### Consistency

Before integration, the Crashes data had no duplicate crash IDs, the People data had no duplicate person IDs, and the Vehicles data had no duplicate crash unit IDs. We also identified inconsistent city abbreviations and placeholder state codes, which we addressed during cleaning.

Consistency refers to whether data follows compatible structures, formats, and relationships across datasets. The three datasets share CRASH_RECORD_ID, which was used as the integration key. Before integration, we compared the unique identifiers to determine whether the datasets could be successfully linked.

The People and Vehicles datasets contained multiple records associated with individual crashes. Directly joining these datasets could have produced duplicate crash records and inflated the number of observations. To prevent this issue, both datasets were aggregated to the crash level before being joined with the Crashes dataset. After integration, the final dataset contained 76,441 rows and 64 columns. No duplicate or missing crash identifiers were identified. All original crash records were preserved, and 76,286 crashes were successfully matched across all three datasets.

Overall, the quality assessment indicates that the integration was reasonably successful. Although some missing information and an inconsistent vehicle unit count remain, these issues were documented rather than hidden or corrected without sufficient evidence. The resulting dataset provides a consistent structure for further analysis while preserving known limitations.

## Data Cleaning

The three Chicago Traffic Crashes datasets were cleaned individually using Python, Pandas, and NumPy in Google Colab before integration. The cleaning process focused on addressing invalid values, inconsistent formatting, missing information, and differences in dataset structure. Working copies of the datasets were created to preserve the original data.

### Crashes Dataset

The Crashes dataset initially contained 76,441 records and 49 columns. Column names were converted to uppercase to establish a consistent naming format across the datasets. Crash dates were converted to datetime format to support date validation and time-based analysis.

During the initial quality assessment, 116 records contained a posted speed limit of zero. These values were replaced with missing values because they were not considered reliable representations of posted speed limits.

Additionally, seven records contained latitude and longitude values of zero. These coordinates were outside the expected geographic boundaries of Chicago. The corresponding latitude, longitude, and location values were replaced with missing values. The number of missing coordinate records increased from 909 to 916 following this correction.

Categorical text values were standardized by removing unnecessary whitespace, converting text to uppercase, and replacing empty strings with missing values. Crash identifiers and location information were excluded from this text standardization to preserve their original structure.

Police notification dates were also converted to datetime format. Validation confirmed that no police notification dates occurred before the corresponding crash dates. Injury totals were compared with their individual injury classifications, and no inconsistencies were identified among the 76,286 records with complete injury information.

The cleaned Crashes dataset retained all 76,441 records and 49 columns, with no duplicate or missing crash identifiers.

### People Dataset

The People dataset initially contained 167,374 records and 29 columns. The quality assessment examined duplicate person identifiers, missing information, age distributions, injury classifications, geographic information, and driver-related characteristics.

City names were standardized by removing unnecessary whitespace and converting text to uppercase. The abbreviation CHGO was replaced with CHICAGO in 397 records. Additionally, 557 city values labeled UNKNOWN were converted to missing values.

State values were standardized using the same formatting approach. A total of 805 records containing the placeholder state value XX were converted to missing values.

ZIP codes were stored as strings to preserve their formatting. Valid ZIP codes were defined as either five-digit ZIP codes or ZIP codes containing an additional four-digit extension. Invalid entries, including incomplete ZIP codes and unknown labels, were replaced with missing values.

Before cleaning, 52,369 ZIP codes were missing. After cleaning, this number increased to 52,482, reflecting the correction of 113 invalid entries.

Age values were examined for potential inaccuracies. No negative ages or ages above 110 were identified, so no age values were modified.

Missing driver-related information was also examined by person type. Driver action and physical condition were missing for all passengers, indicating that some missing values were related to the applicability of these variables rather than necessarily representing collection errors.

The cleaned People dataset retained all 167,374 records and 29 columns. Final validation identified no duplicate person identifiers, missing crash identifiers, invalid crash dates, or remaining invalid ZIP code formats.

### Vehicles Dataset

The Vehicles dataset initially contained 155,584 records and 71 columns. Column names were converted to uppercase, and crash dates were converted to datetime format.

Vehicle manufacturing years were examined to identify potentially inaccurate or placeholder values. The assessment identified 103 records with vehicle years greater than 2027 and 45 records with a vehicle year of 1900. Some records contained clearly unrealistic values, including 9999.

A total of 148 invalid or suspected placeholder vehicle years were replaced with missing values. As a result, the number of missing vehicle years increased from 25,761 to 25,909.

Categorical text values were standardized by removing unnecessary whitespace, converting text to uppercase, and replacing empty strings with missing values. The shared crash identifier was excluded from this operation.

License plate state values containing the placeholder XX were also replaced with missing values.

Missing vehicle identifiers were examined according to unit type. Bicycles, pedestrians, and other non-motor vehicle units frequently lacked vehicle identifiers because these identifiers were not applicable. These records were retained to preserve information about all units involved in crashes.

The cleaned Vehicles dataset retained all 155,584 records and 71 columns. Final validation confirmed that there were no duplicate crash unit identifiers, duplicate non-missing vehicle identifiers, missing crash identifiers, or remaining vehicle years outside the selected valid range.

### Preparation for Integration

Following cleaning, the three datasets were exported as separate CSV files. No records or columns were removed during the cleaning process. Invalid and unsupported values were converted to missing values rather than replaced with estimated information.

The standardized column names, compatible date ranges, and validated crash identifiers allowed the datasets to be integrated using CRASH_RECORD_ID. This approach improved data consistency while preserving the original observations and documenting remaining limitations.

## Findings

We generated the tables and charts below using [analyze_data.py](scripts/analyze_data.py). The overall result is available in [injury_summary.csv](output/injury_summary.csv).

We analyzed 76,441 reported Chicago traffic crashes from March through October 2026 to examine how road conditions, vehicle type, driver age, and driver action were associated with injury involvement. After excluding 155 crashes with missing injury totals, 13,487 of 76,286 crashes (17.68%) involved at least one reported injury. For each category, we divided the number of crashes involving injury by the number with a recorded injury total. This measures injury involvement among reported crashes. Estimating the chance of crashing under a particular condition would require driving exposure data, such as miles traveled in rain or after dark.
Crashes on wet roads had a higher injury share than crashes on dry roads (21.94% versus 18.81%). Similarly, 22.17% of crashes in rain involved injury, compared with 18.45% in clear weather. Wet roads and rain often occur together, so these comparisons cannot isolate their individual effects. Among crashes in darkness on lighted roads, 22.22% involved injury, compared with 17.48% in daylight and 18.15% in the separate darkness category. Road type, speed, traffic volume, and time of day could differ across these groups, so the lighting comparison cannot establish the effect of streetlights.
Some of the largest differences appeared across vehicle categories. Injury was reported in 54.13% of crashes classified under motorcycles over 150 cc (282 of 521), compared with 17.47% of crashes classified under passenger vehicles (9,509 of 54,419). Crashes classified under mopeds or motorized bicycles had a 69.70% injury share, based on 165 crashes. The smaller sample makes that estimate less precise. Because each crash was grouped by its most common recorded vehicle type, these figures describe the crash as a whole and cannot identify which road user was injured.
Among crashes with a recorded average driver age, the injury share was 20.96% in the 18–24 group, 19.73% in the 35–44 group, and 16.62% in the 55–64 group. Average driver age was missing for 20.24% of crashes. Among crashes with known injury outcomes, the injury share was 12.11% when average age was missing and 19.08% when it was recorded. The groups therefore differ in injury involvement, which limits how confidently the age results can be generalized to all crashes.
For driver action, 44.13% of crashes classified under disregarded control devices involved injury, compared with 28.00% for failed to yield and 18.49% for the recorded category “NONE.” The most common action summarizes the actions recorded for a crash and cannot establish which driver caused it. When several actions or vehicle types tied for most common, the integration selected the first mode returned by pandas, so one category could stand in for a crash with multiple recorded values.
Overall, the analysis shows how the share of crashes involving injury varied across recorded categories. The comparisons are unadjusted, and differences in crash circumstances, reporting, and missing data can contribute to the patterns. The results support descriptive conclusions about the crashes in this dataset. Establishing causal effects would require a study design that addresses those differences.

### Visualizations

#### Road surface conditions

![Injury involvement by road surface conditions](output/road_surface.png)

[Underlying results table](output/road_surface.csv)

#### Weather conditions

![Injury involvement by weather conditions](output/weather.png)

[Underlying results table](output/weather.csv)

#### Lighting conditions

![Injury involvement by lighting conditions](output/lighting.png)

[Underlying results table](output/lighting.csv)

#### Vehicle type

![Injury involvement by vehicle type](output/vehicle_type.png)

[Underlying results table](output/vehicle_type.csv)

#### Average driver age

![Injury involvement by average driver age](output/driver_age.png)

[Underlying results table](output/driver_age.csv)

#### Driver action

![Injury involvement by driver action](output/driver_action.png)

[Underlying results table](output/driver_action.csv)

The charts show the percentage of crashes with a recorded injury outcome that involved at least one injury. Some categories contain very few crashes, so high or low percentages in those groups should be interpreted carefully. For example, the motor-driven cycle category contains just one crash.

## Future Work

This project provided several opportunities to learn about data curation, particularly data acquisition, quality assessment, cleaning, integration, and reproducibility. Working with three related datasets demonstrated that having a shared identifier does not automatically guarantee successful integration. Factors such as date ranges, missing information, and differences in dataset structure must also be considered.

### Expanding the Dataset

One opportunity for future work is to expand the date range beyond March through October 2026. Including multiple years of traffic crash data would allow researchers to examine long-term trends and seasonal differences. For example, winter months could provide additional information about how snow, ice, and other weather conditions are associated with crash severity.

A larger time period could also help determine whether observed patterns remain consistent over time or are specific to certain months.

### Incorporating Additional Data Sources

Future research could benefit from incorporating additional datasets related to traffic volume, speed limits, road infrastructure, and construction activity. These sources could provide additional context about the conditions surrounding traffic crashes.

Traffic volume data would be particularly useful because a higher number of crashes in a particular area does not necessarily indicate that the area is more dangerous. Areas with greater traffic volume may naturally experience more crashes. Including traffic volume could support more meaningful comparisons between locations.

Geographic data could also be used to identify areas with higher concentrations of severe crashes and examine whether roadway characteristics contribute to these patterns.

### Improving Data Quality

Although the integration preserved all original crash records, some limitations remain. Missing driver ages, vehicle years, and People records reduce the amount of information available for certain analyses.

Future work could investigate whether missing information is more common among specific crash types or severity levels. Understanding these patterns would help determine whether missing data could introduce bias into the results.

Additional validation could also be performed by comparing reported information with other reliable sources, when available. This could help identify reporting errors and improve confidence in the accuracy of the data.

### Expanding the Analysis

The integrated dataset creates opportunities for more detailed analysis of traffic crash severity. Future research could examine combinations of factors rather than evaluating each characteristic independently. For example, researchers could investigate whether poor lighting combined with wet road conditions is associated with more severe injuries.

Statistical methods and predictive models could also be used to examine relationships between crash characteristics and injury severity. However, these methods would require careful consideration of missing values, potential bias, and the limitations of observational data. Associations identified through the analysis should not automatically be interpreted as causal relationships.

### Lessons Learned

One of the most important lessons from this project was the value of conducting data quality assessments before integration. Our initial integration attempt demonstrated that incompatible date ranges could prevent otherwise related datasets from being successfully combined.

We also learned the importance of understanding the level at which each dataset is organized. Aggregating People and Vehicles records before integration allowed us to preserve the original crash records without creating duplicates.

Finally, this project demonstrated the importance of documentation and reproducibility. Preserving raw data, documenting cleaning decisions, and testing scripts are necessary steps in creating a dataset that others can understand and reuse. These practices improve transparency and make it easier to identify and address potential problems in future research.

A practical next step would be to keep the same raw-data snapshot and add automated validation checks that stop the workflow if the number of crash records unexpectedly changes or if duplicate crash identifiers appear. We could also save more of the pre-cleaning quality summaries as separate tables rather than relying on the terminal output. This would make it easier for another person to compare the original data with the cleaned data and understand why each cleaning decision was made.

We would also like to improve the way we represent vehicle types and driver actions. Using the most common category per crash makes integration easier, but it can hide differences between the units involved in the same incident. A future version could retain additional crash-level indicators, such as whether any motorcycle was involved, while keeping one row per crash. This would let us ask more specific questions without duplicating observations.

## Challenges

Throughout the project, we encountered several challenges related to data acquisition, data quality, integration, and reproducibility. These challenges demonstrated the importance of preparing and evaluating data before conducting an analysis.

One of the most significant challenges was the difference in date ranges across the original datasets. During our initial integration attempt, we discovered that the datasets did not contain matching crash identifiers. Although all three datasets shared the same identifier field, their records represented different periods. This prevented us from successfully combining the datasets. To resolve this issue, we retrieved all three datasets again using a consistent date range from March 1 through October 31, 2026. This allowed us to establish meaningful relationships between the datasets.

Another challenge was the size of the datasets. The Chicago Traffic Crashes datasets contain large amounts of information, making downloading and processing the data more difficult. We addressed this issue by retrieving records through the Chicago Data Portal API in batches of 50,000 records. This approach allowed us to collect the required data without requesting the entire dataset at once. We also stored the raw datasets in a compressed ZIP file on Box to make the files easier to distribute and preserve.

Data integration presented an additional challenge because the datasets represented different levels of information. The Crashes dataset contained one record per crash, while the People and Vehicles datasets could contain multiple records for the same crash. Directly joining these datasets would have created duplicate records and potentially inflated injury and vehicle counts. To address this problem, we aggregated the People and Vehicles datasets to the crash level before performing left joins. This ensured that the integrated dataset maintained one record per crash.

Missing information was another important challenge. Some crashes did not have corresponding People or driver records, and certain variables contained missing values. Removing every incomplete record would have reduced the size of the dataset and potentially introduced bias. Instead, we preserved all original crash records and retained missing values when the necessary information was unavailable.

We also identified an inconsistency between the number of units reported in the Crashes dataset and the number of associated records in the Vehicles dataset for one crash. Since we could not determine which source contained the correct information, we documented the inconsistency rather than making an unsupported correction.

Finally, reproducibility required us to move beyond the original Google Colab notebooks. We converted the integration process into a standalone Python script and tested it locally. The generated outputs were compared with the original integration results to confirm that the script reproduced them successfully. We then connected the separate scripts using the [Snakefile](Snakefile). On December 6, 2026, we tested the full workflow from a fresh GitHub clone. All seven workflow jobs completed successfully, and the SHA-256 checksums matched for all three raw files. The integrated dataset and the analysis results matched the reported findings, apart from rounding. This gave us a way to reproduce the project without manually running each notebook.

Another issue came up when we tried to share our generated results through GitHub. The integrated CSV was too large for the browser uploader, even though the smaller tables and charts could be uploaded normally. Because the integrated file can be regenerated using our workflow, the analysis does not depend on someone manually downloading a copy of that output.

## Reproducing

Our project uses Snakemake to automate the entire workflow from data acquisition through analysis. We successfully tested the complete workflow using Python 3.13.5. The required software dependencies are listed in [requirements.txt](requirements.txt), and a record of the installed packages is available in [environment.txt](environment.txt).

All datasets are accessible through our [shared Box folder](https://uofi.box.com/s/mzlfx8xnymp7of6ui5m4s8jlmvcnubl8). The automated workflow uses the preserved [raw dataset archive](https://uofi.box.com/s/2jcjhefa5sg234kzdbxh44dfb8nuuhnt) to ensure consistent results.

Finally, reproducibility required us to move beyond the original Google Colab notebooks. We converted the integration process into a standalone Python script and tested it locally. The generated outputs were compared with the original integration results to confirm that the script reproduced them successfully. Additional workflow automation is needed to connect the remaining stages of the project.

These challenges highlighted that successful data integration requires more than combining files. It involves understanding the structure of each dataset, identifying quality issues, making appropriate cleaning decisions, and documenting the steps necessary to reproduce the results.
Reproducing

This project can be reproduced from our GitHub repository (https://github.com/roqayaelmenshawy2/data-curation-project). The workflow is automated with Snakemake, so the full pipeline from raw data to the final analysis outputs runs from a single command.

Environment. The workflow requires Python [version], Snakemake [version], pandas, NumPy, and requests, which can be installed with [pip install -r requirements.txt]. The original acquisition and cleaning code was developed in Google Colab using Python 3.13, pandas 2.2.3, NumPy 2.4.6, and requests 2.32.4. Those notebooks are kept in the repository's notebooks/ folder.

Data acquisition. The three datasets (Traffic Crashes – Crashes, People, and Vehicles) come from the Chicago Data Portal API. Each request filtered for crashes from March 1, 2026 through October 31, 2026 and retrieved records in batches of 50,000. The datasets must use the same date range. Our first integration attempt failed because they covered different periods and shared no crash identifiers. The data was accessed on December 3, 2026. Because the Data Portal is updated over time, a new download may return slightly different records. The raw files (Crashes: 76,441 records, People: 167,374, Vehicles: 155,584, total 399,399) are also preserved in a ZIP file on Box (https://uofi.box.com/s/gnv46ken84j1y1oecbf3112akzv1tsnm). Opening the folder requires UIUC credentials. If the files are extracted into the raw_data/ folder, the workflow can run from them directly. The download step also checks the files against checksums.txt to confirm they match the copies used in our analysis.

Running the workflow. From the repository root, run [snakemake --cores 1]. Snakemake runs these steps in order and reruns a step only when its inputs have changed:

Download. scripts/download_data.py [retrieves / verifies] the three raw datasets in raw_data/.
Clean. clean_crashes.py, clean_people.py, and clean_vehicles.py apply the cleaning steps described in the Data Cleaning section and write one cleaned CSV per dataset to cleaned_data/.
Integrate. integrate_data.py aggregates People and Vehicles to the crash level and left joins them to Crashes on CRASH_RECORD_ID. It writes Traffic_Crashes_Integrated_Mar_Oct_2026.csv and a post-integration quality summary, Integration_Data_Quality.csv, to output/.
Analyze. analyze_data.py writes injury_summary.csv and a CSV table and PNG chart for each of six groupings: road surface, weather, lighting, vehicle type, driver age, and driver action.

Validation. The workflow was run from a fresh clone of the repository and produced the expected integrated dataset of 76,441 rows and 64 columns. The integration script was also tested locally, and its outputs matched the results from the original Colab integration. The integration checks confirm that:

all 76,441 crash records are preserved
76,286 crashes match across all three datasets
there are no duplicate or missing crash identifiers
there are no inconsistent injury counts among the records compared

It also documents 155 crashes without People records, 355 without driver records, and one inconsistent vehicle unit count. Where several categories tied for the most common value, the integration used the first mode returned by pandas. This choice is deterministic for the same input and pandas version.

Limitations. The raw file names still include 2025_2026 from an earlier version of the project, but the files contain only March through October 2026 crashes. The workflow depends on the live Data Portal API, so exact reproduction relies on the preserved raw copies and checksums.

Data use. The data was provided by the City of Chicago and has been modified for use from its original source. The City makes no claims as to the content, accuracy, timeliness, or completeness of the data, and the data is subject to change at any time. It is used at one's own risk.

### Steps

Run these commands in a terminal:

```bash
git clone https://github.com/roqayaelmenshawy2/data-curation-project.git
cd data-curation-project
git checkout final-project
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
snakemake --cores 1
```

On Windows PowerShell, activate the environment with `.venv\Scripts\Activate.ps1` instead of the `source` line. If PowerShell blocks the script, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` first.

### What the workflow does

The [Snakefile](Snakefile) runs these steps in order and skips any step whose inputs have not changed:

| Step | Script | Output |
| --- | --- | --- |
| 1. Download and verify | [download_data.py](scripts/download_data.py) | Downloads the raw datasets from [Box](https://uofi.box.com/s/2jcjhefa5sg234kzdbxh44dfb8nuuhnt), extracts them to `raw_data/`, and checks each file's SHA-256 hash against [checksums.txt](checksums.txt) |
| 2. Clean | [clean_crashes.py](scripts/clean_crashes.py), [clean_people.py](scripts/clean_people.py), [clean_vehicles.py](scripts/clean_vehicles.py) | One cleaned CSV per dataset in `cleaned_data/` |
| 3. Integrate | [integrate_data.py](scripts/integrate_data.py) | `output/Traffic_Crashes_Integrated_Mar_Oct_2026.csv` and `output/Integration_Data_Quality.csv` |
| 4. Analyze | [analyze_data.py](scripts/analyze_data.py) | `output/injury_summary.csv`, plus a CSV table and PNG chart for each of six groupings: road surface, weather, lighting, vehicle type, driver age, and driver action |

The raw files keep the names `Traffic_Crashes_*_2025_2026.csv` from an earlier version of the project, but they contain only March 1 through October 31, 2026 crashes.

### Expected results

- The integrated dataset has 76,441 rows and 64 columns.
- 76,286 crashes match across all three datasets, and there are no duplicate or missing crash identifiers.
- The analysis reports 76,286 crashes with known injury outcomes, of which 13,487 involved at least one injury (17.68%).
- The download step prints `MATCH` for all three raw files. It stops with an error if a checksum does not match.

We tested the full workflow from a fresh GitHub clone on December 6, 2026. All seven workflow jobs finished successfully, and the outputs matched the results reported here, apart from rounding.

### Notes on data and software

- **Original acquisition.** We first retrieved the data from the Chicago Data Portal API (March 1 through October 31, 2026, in batches of 50,000 records, accessed December 3, 2026). The code is in the [notebooks](notebooks/) folder. Because the Portal is updated over time, a new API download could return slightly different records. The workflow therefore uses the preserved copies on Box, which the checksums verify.
- **Integrated dataset.** The integrated CSV is regenerated by the workflow. A copy is also available on [Box](https://uofi.box.com/s/63mr87cpnixhr5rib1qv4ye0f5stntto) because the file is too large for GitHub's browser upload.
- **Dependencies.** Versions are pinned in [requirements.txt](requirements.txt): pandas 2.2.3, NumPy 2.2.6, matplotlib 3.10.8, requests 2.32.5, and Snakemake 9.6.2. The original Colab notebooks used Python 3.13, pandas 2.2.3, NumPy 2.4.6, and requests 2.32.4.
- **Other documentation.** See [metadata.json](metadata.json) (DCAT metadata) and [data_dictionary.md](data_dictionary.md) (variable definitions).
- **Licenses.** Our code is under the [MIT License](LICENSE). The source data remains subject to the City of Chicago Data Portal Terms of Use.

### Data disclaimer

This project uses data that has been modified for use from its original source, www.cityofchicago.org, the official website of the City of Chicago. The City of Chicago makes no claims as to the content, accuracy, timeliness, or completeness of the data provided here. The data is subject to change at any time. It is understood that the data is being used at one's own risk.

## References

### Data

Chicago Data Portal. (n.d.). *Traffic Crashes – Crashes* [Data set]. City of Chicago. https://data.cityofchicago.org/Transportation/Traffic-Crashes-Crashes/85ca-t3if (accessed December 3, 2026)

Chicago Data Portal. (n.d.). *Traffic Crashes – People* [Data set]. City of Chicago. https://data.cityofchicago.org/Transportation/Traffic-Crashes-People/u6pd-qa9d (accessed December 3, 2026)

Chicago Data Portal. (n.d.). *Traffic Crashes – Vehicles* [Data set]. City of Chicago. https://data.cityofchicago.org/Transportation/Traffic-Crashes-Vehicles/68nd-jvt3 (accessed December 3, 2026)

City of Chicago. (n.d.). *Data terms of use*. Chicago Data Portal. https://www.chicago.gov/city/en/narr/foia/data_disclaimer.html

Elmenshawy, R., Geier, C., Khan, S., & Li, S. (2026). *Chicago traffic crashes raw datasets, March 1–October 31, 2026* [Data set]. University of Illinois Box. https://uofi.box.com/s/2jcjhefa5sg234kzdbxh44dfb8nuuhnt

Elmenshawy, R., Geier, C., Khan, S., & Li, S. (2026). *Factors associated with traffic crash severity in Chicago: Integrated dataset* [Data set]. University of Illinois Box. https://uofi.box.com/s/63mr87cpnixhr5rib1qv4ye0f5stntto

### Software

Elmenshawy, R., Geier, C., Khan, S., & Li, S. (2026). *data-curation-project* [Computer software]. GitHub. https://github.com/roqayaelmenshawy2/data-curation-project

Harris, C. R., Millman, K. J., van der Walt, S. J., et al. (2020). Array programming with NumPy. *Nature, 585*, 357–362. https://doi.org/10.1038/s41586-020-2649-2

Hunter, J. D. (2007). Matplotlib: A 2D graphics environment. *Computing in Science & Engineering, 9*(3), 90–95. https://doi.org/10.1109/MCSE.2007.55

McKinney, W. (2010). Data structures for statistical computing in Python. In *Proceedings of the 9th Python in Science Conference* (pp. 56–61). https://doi.org/10.25080/Majora-92bf1922-00a

Mölder, F., Jablonski, K. P., Letcher, B., et al. (2021). Sustainable data analysis with Snakemake. *F1000Research, 10*, 33. https://doi.org/10.12688/f1000research.29032.2

Python Software Foundation. (n.d.). *Python* (Version 3.13.5) [Computer software]. https://www.python.org/

Reitz, K. (n.d.). *Requests: HTTP for humans* (Version 2.32.5) [Computer software]. https://requests.readthedocs.io/

The pandas development team. (2024). *pandas-dev/pandas: Pandas* (Version 2.2.3) [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.3509134

Google. (n.d.). *Google Colaboratory* [Computer software]. https://colab.research.google.com/
