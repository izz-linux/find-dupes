import os
import argparse
import hashlib

def file_hash(path, chunk_size=4 * 1024 * 1024):  # 4MB chunks
    hasher = hashlib.sha256()
    try:
        with open(path, 'rb') as f:
            while chunk := f.read(chunk_size):
                hasher.update(chunk)
        return hasher.hexdigest()
    except Exception as e:
        print(f"Could not hash {path}: {e}")
        return None

def find_duplicates(directory):
    hash_map = {}
    found = False
    for root, dirs, files in os.walk(directory):
        for file in files:
            file_path = os.path.join(root, file)
            h = file_hash(file_path)
            if h:
                if h in hash_map:
                    if not found:
                        print("Duplicate files:")
                        found = True
                    count = len(hash_map[h]) + 1
                    print(f"\nDuplicate found! This file has {count - 1} duplicate(s):")
                    print(f"  {file_path}")
                    for prev in hash_map[h]:
                        print(f"  {prev}")
                hash_map.setdefault(h, []).append(file_path)
    if not found:
        print("No duplicate files found.")

def main():
    parser = argparse.ArgumentParser(description='Find duplicate files in a directory tree (by content, not name).')
    parser.add_argument('directory', type=str, help='Path to the directory to scan')
    args = parser.parse_args()
    find_duplicates(args.directory)

if __name__ == '__main__':
    main()
