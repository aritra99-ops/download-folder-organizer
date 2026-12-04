# Download Folder Organizer

A small Python 3.12 command-line tool that sorts files in a folder into category
folders based on file extensions. It uses only Python's standard library.

## Features

- Sorts images, documents, spreadsheets, videos, music, archives, code, and other files.
- Runs in **dry-run mode by default**: it previews moves and does not change files.
- Moves files only when you pass `--apply`.
- Handles a folder that does not exist and paths that are not folders.
- Avoids overwriting files by adding `_1`, `_2`, etc. to duplicate destination names.
- Uses `pathlib`; no third-party packages are required.

## Requirements

- Python 3.12
- Git

## Setup (macOS)

Open Terminal and move into this project folder:

```bash
cd path/to/download-folder-organizer
```

Create and activate a virtual environment:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

Install the requirements:

```bash
python -m pip install -r requirements.txt
```

`requirements.txt` is intentionally empty because this project uses only the
Python standard library.

## Safe test using a sample folder

Create a test folder and a few sample files:

```bash
mkdir -p ~/organizer-demo
touch ~/organizer-demo/photo.jpg
touch ~/organizer-demo/notes.txt
touch ~/organizer-demo/data.csv
```

Preview the changes (nothing moves):

```bash
python organize_downloads.py ~/organizer-demo
```

If the preview looks correct, perform the moves:

```bash
python organize_downloads.py ~/organizer-demo --apply
```

Check the result:

```bash
find ~/organizer-demo -maxdepth 2 -type f
```

## Usage on your real Downloads folder

First preview:

```bash
python organize_downloads.py ~/Downloads
```

Only after checking the preview, run:

```bash
python organize_downloads.py ~/Downloads --apply
```

**Important:** Start with the sample folder. Do not use `--apply` on your real
Downloads folder until you understand the preview.

## How it works

1. `get_category()` checks the file extension and chooses a category.
2. `get_unique_destination()` checks whether the destination filename already exists.
3. `organize_folder()` validates the folder, lists its files, and previews or moves them.
4. `main()` reads the command-line arguments and calls the organizer.

## Before and After Organization

### Before Organization

The test folder contains unorganized files.

![Before Organization](screenshots/before.png)

### After Organization

The Python script automatically organizes files into Documents, Images and Spreadsheets folders.

![After Organization](screenshots/after.png)


## Git history requirement

The assignment asks for at least 5 commits across 3 or more days. Make genuine
progress commits on separate days. For example:

- Day 1: project setup and requirements file.
- Day 1: initial organizer and category mapping.
- Day 2: dry-run mode and safe filename handling.
- Day 3: README and real test screenshots.
- Day 3: final fixes and verification.

Do not create fake or backdated commits. Push the completed repository to GitHub.

## Limitations

The tool organizes files directly inside the selected folder; it does not
recursively reorganize files inside existing subfolders. It does not delete files.

## Testing

The project was manually tested using Python 3.12.10 in a virtual environment.

| Test Case | Result |
| --- | --- |
| Python environment verification | Passed |
| Missing folder handling | Passed |
| Dry-run mode | Passed |
| Actual file organization | Passed |
| Duplicate filename handling | Passed |
| Final folder structure verification | Passed |

All sample files were successfully organized into their respective categories. Duplicate filenames were automatically renamed without overwriting existing files.