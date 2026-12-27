import hashlib
import json
import os
import sys

HASH_FILE = "hashes.json"
USAGE = "Usage: python3 integrity.py init|check FOLDER"


def hash_file(path):
    sha256 = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            sha256.update(chunk)
    return sha256.hexdigest()


def hash_folder(folder):
    hashes = {}
    for root, dirs, files in os.walk(folder):
        for name in files:
            if name in (".DS_Store", HASH_FILE):
                continue
            path = os.path.join(root, name)
            hashes[path] = hash_file(path)
    return hashes


def save_hashes(hashes):
    with open(HASH_FILE, "w") as f:
        json.dump(hashes, f, indent=2, sort_keys=True)


def load_hashes():
    with open(HASH_FILE) as f:
        return json.load(f)


def compare(old, new):
    modified = [p for p in new if p in old and new[p] != old[p]]
    added = [p for p in new if p not in old]
    deleted = [p for p in old if p not in new]
    return sorted(modified), sorted(added), sorted(deleted)


def cmd_init(folder):
    hashes = hash_folder(folder)
    save_hashes(hashes)
    print(f"Baseline saved: {len(hashes)} files recorded in {HASH_FILE}")
    return 0


def cmd_check(folder):
    try:
        baseline = load_hashes()
    except FileNotFoundError:
        print("No baseline found. Run the init command first.")
        return 1

    current = hash_folder(folder)
    modified, added, deleted = compare(baseline, current)

    for path in modified:
        print("MODIFIED:", path)
    for path in added:
        print("NEW:", path)
    for path in deleted:
        print("DELETED:", path)

    if modified or added or deleted:
        return 1
    print("No changes detected.")
    return 0


def main():
    if len(sys.argv) != 3:
        print(USAGE)
        sys.exit(1)

    command = sys.argv[1]
    folder = os.path.normpath(sys.argv[2])

    if not os.path.isdir(folder):
        print(f"Error: {folder} is not a folder.")
        sys.exit(1)

    if command == "init":
        sys.exit(cmd_init(folder))
    elif command == "check":
        sys.exit(cmd_check(folder))
    else:
        print(f"Unknown command: {command}")
        print(USAGE)
        sys.exit(1)


if __name__ == "__main__":
    main()


















