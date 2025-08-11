import os
import importlib.util
import re
from pathlib import Path

def extract_functions(file_path):
    functions = []
    with open(file_path, 'r') as f:
        for line in f:
            match = re.match(r'def (\w+)\(', line)
            if match:
                functions.append(match.group(1))
    return functions

def extract_required_packages(file_path):
    packages = set()
    with open(file_path, 'r') as f:
        for line in f:
            match = re.match(r'import (\w+)', line)
            if match:
                packages.add(match.group(1))
            match_from = re.match(r'from (\w+)', line)
            if match_from:
                packages.add(match_from.group(1))
    # Remove standard library modules (basic filter)
    stdlib = {'os', 're', 'argparse', 'hashlib', 'tempfile', 'shutil', 'builtins', 'pytest', 'Path'}
    return sorted(list(packages - stdlib))

def get_run_instructions(main_file):
    return f"To run the program, use:\n\n    python {main_file} <directory>\n"

def update_readme():
    main_file = 'find_dupes.py'
    readme_path = 'README.md'
    functions = extract_functions(main_file)
    packages = extract_required_packages(main_file)
    instructions = get_run_instructions(main_file)
    info = f"""
# Find Dupes

## Functions
{chr(10).join(f'- {fn}' for fn in functions)}

## Required Packages
{chr(10).join(f'- {pkg}' for pkg in packages) if packages else 'None (only standard library)'}

## Instructions
{instructions}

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
"""
    with open(readme_path, 'w') as f:
        f.write(info.strip() + '\n')

if __name__ == '__main__':
    update_readme()
