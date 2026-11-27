#  File-Triage-and-Hash-Analysis

## Scripting Project

For my project I chose scenario C, which is based on File Triage & Hash Analysis. The python script automates file triage by collecting file metadata, calculating SHA-256 hashes, compares hashes against a reference database and identifies duplicate files.

### Features

- Automated file discovery
- File metadata collection
- SHA-256 hash calculations
- Known and Unkown file classification
- Duplicate files detection
- Custom folder selection
- Error handling
- CSV report generator
- File triage Summary

### Requirements

- Python

The python script uses these library modules:

- hashlib
- csv
- pathlib
- datetime

### How to run the python code

1. Download the repository
2. Open File_triage_project folder in VS Code
3. Open a terminal
4. Run the python file
5. Press ENTER to analyse the default samples in the doler or enter a certain folder

### Project Files

- file_triage.py - Main python script
- hashes_reference.csv - The reference hash database
- Samples - Folder that contains all 5 sample files
- triage_reports.csv - The automatic generated report analysis

### Testing Results

- Total files analysed: 5
- Known files: 3
- Unknown files: 2
- Duplicated groups: 1
- Files skipped

The files "sample_a.txt" and "sample_b.txt" were identified as duplicates because they have identical SHA-256 hashes

### Cybersecurity Relevence

File hashing is useful  in digital forensics, file integrity verification and identifying previously known files.

A known file has a matching hash in the reference database. An unknown file does not have a matching reference hash. An unknown classification does not always mean that a file is malicious.

### Limitations

- The script doesnt scan subfolders
- The entire file are read during hash calculations
- Hash analysis alone doesnt determine whether a file is malicious
- The classifications depends on the contents of the reference database.
