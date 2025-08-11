# Find Dupes

## Functions
- file_hash
- find_duplicates
- main

## Required Packages
None (only standard library)

## Instructions
To run the program, use:

    python find_dupes.py <directory>


## Test Suite
- Test file: `test_find_dupes.py`
- Framework: pytest
- To run tests: `pytest test_find_dupes.py`
- Tests include:
    - No duplicates present
    - Duplicates present
    - Nested duplicates
    - Unreadable file handling

## Other Information
- Scans a directory tree for duplicate files by content (using SHA-256 hash)
- Prints duplicates as soon as they are found, with their locations and count
- Handles large files efficiently (4MB read chunks)
