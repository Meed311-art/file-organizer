"""
File organizer
Sorts every file in a target folder into subfolders based on its
type (Images, Documents, Spreadsheets, Archives, ...).

Usage:
    python organize.py /path/to/folder

If no folder is given, it organizes the current folder.
"""

import shutil
import sys
from pathlib import Path

# Map file extensions to destination folder names
CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".md", ".ppt", ".pptx"],
    "Spreadsheets": [".xls", ".xlsx", ".csv", ".tsv"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Audio": [".mp3", ".wav", ".flac", ".m4a"],
    "Video": [".mp4", ".mov", ".avi", ".mkv"],
    "Code": [".py", ".js", ".html", ".css", ".json", ".c", ".cpp"],
}


def category_for(extension):
    for category, extensions in CATEGORIES.items():
        if extension.lower() in extensions:
            return category
    return "Others"


def organize(folder):
    folder = Path(folder)
    if not folder.is_dir():
        print(f"Error: {folder} is not a valid folder.")
        return

    moved = 0
    for item in folder.iterdir():
        # skip subfolders and this script itself
        if item.is_file() and item.name != Path(__file__).name:
            target_dir = folder / category_for(item.suffix)
            target_dir.mkdir(exist_ok=True)
            shutil.move(str(item), str(target_dir / item.name))
            moved += 1

    print(f"Done. Organized {moved} files into subfolders inside {folder}.")


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "."
    organize(target)
