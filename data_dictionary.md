# Data dictionary

All files are CSV. Raw data comes from the Chicago Data Portal. The cleaned files preserve the original rows and standardize or validate selected fields. The integrated dataset has one row per crash, linked by `CRASH_RECORD_ID`. Missing values are represented by empty CSV fields. The following dictionary documents the fields central to integration and analysis.

| Field | Source | Meaning |
|---|---|---|
| CRASH_RECORD_ID | All | Shared crash identifier; unique in crash-level data |
| CRASH_DATE | All | Recorded date and time of crash |
| PERSON_ID | People | Person record identifier |
| PERSON_TYPE | People | Role of person involved, e.g. driver or passenger |
| AGE | People | Recorded age in years |
| INJURY_CLASSIFICATION | People | Recorded injury category |
| DRIVER_ACTION | People | Recorded driver action |
| CITY, STATE, ZIPCODE | People | Recorded geographic address fields; ZIP stored as text |
| CRASH_UNIT_ID | Vehicles | Identifier of crash unit |
| VEHICLE_ID | Vehicles | Vehicle identifier, where applicable |
| VEHICLE_YEAR | Vehicles | Model year; invalid years replaced with missing |
| VEHICLE_TYPE | Vehicles | Recorded vehicle category |
| UNIT_TYPE | Vehicles | Type of unit involved |
| OCCUPANT_CNT | Vehicles | Recorded occupant count |
| WEATHER_CONDITION | Crashes | Recorded weather conditions |
| LIGHTING_CONDITION | Crashes | Recorded lighting conditions |
| ROADWAY_SURFACE_COND | Crashes | Recorded roadway surface condition |
| POSTED_SPEED_LIMIT | Crashes | Posted speed limit; zero treated as missing |
| LATITUDE, LONGITUDE, LOCATION | Crashes | Crash location; zero coordinate pair treated as missing |
| NUM_UNITS | Crashes | Number of units reported in crash |
| INJURIES_TOTAL | Crashes | Total reported injuries |
| INJURIES_FATAL | Crashes | Reported fatal injuries |
| INJURIES_INCAPACITATING | Crashes | Reported incapacitating injuries |
| INJURIES_NON_INCAPACITATING | Crashes | Reported non-incapacitating injuries |
| INJURIES_REPORTED_NOT_EVIDENT | Crashes | Reported injuries not evident |
| TOTAL_PEOPLE | Integrated | Count of person identifiers per crash |
| TOTAL_DRIVERS | Integrated | Count of records classified as drivers |
| AVERAGE_PERSON_AGE | Integrated | Mean known person age |
| TOTAL_INJURED_PEOPLE | Integrated | Count of records in four injury categories, including fatal |
| TOTAL_FATAL_INJURIES | Integrated | Count classified as fatal |
| KNOWN_INJURY_RECORDS | Integrated | Count of nonmissing injury classifications |
| AVERAGE_DRIVER_AGE | Integrated | Mean known driver age |
| YOUNGEST_DRIVER_AGE | Integrated | Minimum known driver age |
| OLDEST_DRIVER_AGE | Integrated | Maximum known driver age |
| MOST_COMMON_DRIVER_ACTION | Integrated | First mode of recorded driver actions |
| TOTAL_UNITS | Integrated | Count of crash unit identifiers |
| TOTAL_IDENTIFIED_VEHICLES | Integrated | Count of nonmissing vehicle identifiers |
| AVERAGE_VEHICLE_YEAR | Integrated | Mean known vehicle year |
| TOTAL_OCCUPANTS | Integrated | Sum of known occupant counts; missing if all missing |
| MOST_COMMON_VEHICLE_TYPE | Integrated | First mode of recorded vehicle types |

For other original fields, consult the source data dictionaries: [Crashes](https://data.cityofchicago.org/d/85ca-t3if), [People](https://data.cityofchicago.org/d/u6pd-qa9d), [Vehicles](https://data.cityofchicago.org/d/68nd-jvt3).
