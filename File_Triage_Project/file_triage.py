import hashlib
import csv
from pathlib import Path
from datetime import datetime

#This Finds all the files in the file triage folder.
def find_files(folder):
    files = []

    if not Path(folder).is_dir():
        print("Error: Sample folder does not exist.")
        return files

    for file in Path(folder).iterdir():
        if file.is_file():
            files.append(file)
    
    return files

#This calculates the SHA-256 hash of a file.
def calculate_hash(file_path):
    with open(file_path, "rb") as file:
        data = file.read()

    sha256_hash = hashlib.sha256(data).hexdigest()

    return sha256_hash

#This collects all file metadata and SHA-256 hash.
def get_file_info(file_path):
    file_info = {
        "filename": file_path.name,
        "extension": file_path.suffix,
        "size": file_path.stat().st_size,
        "last_modified": datetime.fromtimestamp(file_path.stat().st_mtime).strftime("%d-%m-%Y %H:%M:%S"),
        "sha256": calculate_hash(file_path)
    }

    return file_info

#This loads and validates the reference hashes from the CSV file.
def load_reference_hashes(filename):
    reference_hashes = {}

    try:
        with open(filename, "r", newline="") as file:
            reader = csv.DictReader(file)

            if reader.fieldnames is None:
                print("Error: Reference CSV is empty.")
                return None

            if "sha256" not in reader.fieldnames or "label" not in reader.fieldnames:
                print("Error: Invalid reference CSV columns.")
                return None

            for row in reader:
                reference_hashes[row["sha256"]] = row["label"]

    except FileNotFoundError:
        print("Error: Reference CSV not found.")
        return None

    except (OSError, KeyError, csv.Error):
        print("Error: Unable to read reference CSV.")
        return None

    return reference_hashes

#This classifies files as either known or unkown using reference hashes.
def classify_file(file_hash, reference_hashes):
    if file_hash in reference_hashes:
        return "KNOWN"
    else:
        return "UNKNOWN"

#This identifies duplicaate files by grouping the identical SHA-256 hashes.
def find_duplicates(results):
    hash_groups = {}

    for info in results:
        file_hash = info["sha256"]

        if file_hash not in hash_groups:
            hash_groups[file_hash] = []

        hash_groups[file_hash].append(info["filename"])

    duplicates = {}

    for file_hash, filenames in hash_groups.items():
        if len(filenames) > 1:
            duplicates[file_hash] = filenames

    return duplicates

#This exports file analysis results to a CSV report.
def export_results(results, filename):
    fieldnames = [
        "filename",
        "extension",
        "size",
        "last_modified",
        "sha256",
        "status",
        "duplicate"
    ]

    try:
        with open(filename, "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)

            writer.writeheader()
            writer.writerows(results)

        print("Results exported to:", filename)

    except OSError:
        print("Error: Unable to save CSV report.")

reference_hashes = load_reference_hashes("hashes_reference.csv")

if reference_hashes is None:
    exit()

folder = input("Enter folder path (press Enter for Samples): ")

if folder == "":
    folder = "Samples"

if not Path(folder).is_dir():
    print("Error: Sample folder does not exist.")
    exit()

files = find_files(folder)

results = []

print("Number of files found:", len(files))

for file in files:
    try:
        info = get_file_info(file)

    except OSError as error:
        print("Unable to read file:", file.name)
        print("Error", error)
        continue

    status = classify_file(info["sha256"], reference_hashes)

    info["status"] = status
    results.append(info)

    print(f"Filename: {info['filename']}")
    print(f"Extension: {info['extension']}")
    print(f"Size: {info['size']} bytes")
    print(f"Last Modified: {info['last_modified']}")
    print(f"SHA-256: {info['sha256']}")
    print(f"Status: {status}")
    print("-" * 70)

duplicates = find_duplicates(results)

print("\nDUPLICATE FILE SUMMARY")
print("-" * 40)

if duplicates:
    for file_hash, filenames in duplicates.items():
        print("Matching hash:", file_hash)
        print("Duplicate files:", ",".join(filenames))
        print("Number of copies:", len(filenames))
else:
    print("No duplicate files found")

for info in results:
    if info["sha256"] in duplicates:
        info["duplicate"] = "YES"
    else:
        info["duplicate"] = "NO"

export_results(results, "triage_reports.csv")

known_count = 0
unknown_count = 0

for info in results:
    if info["status"] == "KNOWN":
        known_count += 1
    else:
        unknown_count += 1

print(f"\nFILE TRIAGE SUMMARY")
print(f"=" * 40)
print(f"Total files found:", len(files))
print(f"Files analysed:", len(results))
print(f"Files skipped:", len(files) - len(results))
print(f"Known files:", known_count)
print(f"Unknown files:", unknown_count)
print(f"Duplicate groups", len (duplicates))