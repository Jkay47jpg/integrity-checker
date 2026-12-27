# file  integrity-checker

A Python command-line tool that detects changes to files in a folder by comparing SHA-256 hashes against a saved baseline.

I built this as a beginner cyber security project to learn hashing, file handling and how file integrity monitoring works.

## What it does

- Scans a folder and its subfolders
- Calculates a SHA-256 hash for every file
- Saves the hashes as a baseline (`hashes.json`)
- On later runs, reports files that are **modified**, **new** or **deleted**
- Returns exit code 1 when changes are found, 0 when there are none, so it can be used in scripts

## How to run it

Requires Python 3 and no extra packages.

1. Download or clone this repository.
2. Create a small demo folder:

```
mkdir -p demo/sub
echo first file > demo/a.txt
echo second file > demo/b.txt
echo inside subfolder > demo/sub/c.txt
```

3. Save a baseline:

```
python3 integrity.py init demo
```

4. Check for changes (none yet):

```
python3 integrity.py check demo
```

5. Make some changes and check again:

```
echo changed > demo/b.txt
echo new file > demo/d.txt
rm demo/a.txt
python3 integrity.py check demo
```

## Example output

```
MODIFIED: demo/b.txt
NEW: demo/d.txt
DELETED: demo/a.txt
```

## How it works

- Files are read in 4KB chunks, so large files don't need to fit in memory
- A dictionary maps each file path to its hash, saved as JSON
- Comparing the saved and current dictionaries finds modified, new and deleted files
- Hashes check file *content*, so changing a file and then restoring it is not reported

## Limitations

- The baseline file is not protected. Someone who can change your files could also change the baseline, so keep it somewhere safe in real use
- It only runs when you run it. It is not real-time monitoring
- It detects *that* a file changed, not who changed it or why
- It does not track permissions or timestamps

## What I learned

- How SHA-256 hashing works and why a one-character change produces a completely different hash
- Walking folders with `os.walk` and reading files safely in chunks
- Saving and loading data with JSON
- Building a command-line tool with `sys.argv`, functions and exit codes
- Basic error handling for missing files and folders

## Ideas for improvement

- Add an option to update the baseline after approved changes
- Sign or hash the baseline file to detect tampering
- Add `argparse` for a more polished interface
- Write a report to a file

## Licence

MIT
