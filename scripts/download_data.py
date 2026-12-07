import requests
import hashlib
import zipfile
from pathlib import Path

root = Path(__file__).resolve().parent

if root.name == "scripts":
    root = root.parent

url = "https://uofi.box.com/shared/static/2jcjhefa5sg234kzdbxh44dfb8nuuhnt.zip"

raw_dir = root / "raw_data"
raw_dir.mkdir(exist_ok=True)

zip_path = raw_dir / "Traffic_Crashes_Raw_Data.zip"

print("Downloading raw datasets...")

with requests.get(url, stream=True, timeout=180) as response:
    response.raise_for_status()

    with open(zip_path, "wb") as f:
        for chunk in response.iter_content(chunk_size=8192):
            f.write(chunk)

print("Extracting datasets...")

with zipfile.ZipFile(zip_path, "r") as z:
    z.extractall(raw_dir)

print("Verifying SHA-256 checksums...")

with open(root / "checksums.txt") as f:
    for line in f:
        expected, filename = line.strip().split(maxsplit=1)
        file_path = raw_dir / filename

        with open(file_path, "rb") as data:
            actual = hashlib.file_digest(data, "sha256").hexdigest()

        if actual != expected:
            raise ValueError(f"Checksum mismatch: {filename}")

        print(f"{filename}: MATCH")

zip_path.unlink()

print("Download and verification complete!")