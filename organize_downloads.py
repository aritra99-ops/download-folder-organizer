"""
Organize files in a folder into categories based on their file extensions.

The script previews changes by default. Use --apply to move files.
"""

import argparse
from pathlib import Path


CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg", ".heic"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt"},
    "Spreadsheets": {".csv", ".xls", ".xlsx", ".ods"},
    "Videos": {".mp4", ".mov", ".mkv", ".avi", ".webm"},
    "Music": {".mp3", ".wav", ".aac", ".flac", ".m4a"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Code": {".py", ".js", ".html", ".css", ".java", ".c", ".cpp"},
}


def get_category(file_path):
    """Return the category folder for a file based on its extension."""
    extension = file_path.suffix.lower()

    for category, extensions in CATEGORIES.items():
        if extension in extensions:
            return category

    return "Others"


def get_unique_destination(destination):
    """Return an unused destination path, adding a number if necessary."""
    if not destination.exists():
        return destination

    counter = 1
    while True:
        new_name = f"{destination.stem}_{counter}{destination.suffix}"
        new_destination = destination.with_name(new_name)

        if not new_destination.exists():
            return new_destination

        counter += 1


def organize_folder(folder_path, apply_changes=False):
    """Preview or perform file moves in the given folder."""
    if not folder_path.exists():
        print(f"Error: folder does not exist: {folder_path}")
        return

    if not folder_path.is_dir():
        print(f"Error: this path is not a folder: {folder_path}")
        return

    files = [item for item in folder_path.iterdir() if item.is_file()]

    if not files:
        print("No files found to organize.")
        return

    moved_count = 0

    for file_path in files:
        category = get_category(file_path)
        category_folder = folder_path / category
        destination = get_unique_destination(category_folder / file_path.name)

        if apply_changes:
            category_folder.mkdir(exist_ok=True)
            file_path.rename(destination)
            print(f"Moved: {file_path.name} -> {category}/{destination.name}")
        else:
            print(f"Would move: {file_path.name} -> {category}/{destination.name}")

        moved_count += 1

    if apply_changes:
        print(f"\nDone! Organized {moved_count} file(s).")
    else:
        print(f"\nDry run complete. {moved_count} file(s) would be organized.")
        print("No files were changed. Run again with --apply to move them.")


def main():
    """Read command-line options and start the organizer."""
    parser = argparse.ArgumentParser(
        description="Sort files into folders by file type."
    )
    parser.add_argument(
        "folder",
        help="Path to the folder you want to organize",
    )
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Actually move files. Without this option, only preview changes.",
    )

    args = parser.parse_args()
    organize_folder(Path(args.folder).expanduser(), args.apply)


if __name__ == "__main__":
    main()
