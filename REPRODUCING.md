## Reproducing

Use Python 3.13.5 and run the following commands in a terminal:

```bash
git clone https://github.com/roqayaelmenshawy2/data-curation-project.git
cd data-curation-project
git checkout final-project
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
snakemake --cores 1
```

On Windows, activate the environment using `.venv\Scripts\activate` instead. The `final-project` tag must be created before these instructions can be followed.

The [Snakefile](Snakefile) calls [download_data.py](scripts/download_data.py), which retrieves the preserved raw files from [Box](https://uofi.box.com/s/2jcjhefa5sg234kzdbxh44dfb8nuuhnt) and verifies their SHA-256 hashes against [checksums.txt](checksums.txt). The three cleaning scripts ([crashes](scripts/clean_crashes.py), [people](scripts/clean_people.py), [vehicles](scripts/clean_vehicles.py)) profile and clean their respective datasets and write CSV files to `cleaned_data/`. [integrate_data.py](scripts/integrate_data.py) aggregates and joins the cleaned records by `CRASH_RECORD_ID` and writes the integrated dataset and quality summary to `output/`. Finally, [analyze_data.py](scripts/analyze_data.py) produces injury-rate tables and charts in `output/`. The analysis excludes crashes with missing injury totals and calculates injury involvement among reported crashes, rather than the probability of a crash occurring.

The expected integrated dataset contains 76,441 rows and 64 columns. The analysis should report 76,286 known injury outcomes and 13,487 crashes involving injury. See [requirements.txt](requirements.txt), [metadata.json](metadata.json), and [data_dictionary.md](data_dictionary.md) for dependencies and documentation.
