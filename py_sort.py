"""
organize_folder.py
──────────────────
Sorts all files in a target directory into sub‑folders by extension.
© 2025  – edit and reuse freely
"""

from pathlib import Path
import shutil
import sys

# 1️⃣  Configure the folder you want to organize
# • Pass it on the command line:  python organize_folder.py  "C:/Users/you/Downloads"
# • Or hard‑code it here:
TARGET_DIR = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / "Downloads"

# 2️⃣  Map extensions to human‑readable category names
CATEGORIES = {
    # documents
    ".pdf": "PDFs",
    ".doc": "Word",
    ".docx": "Word",
    ".ppt": "PowerPoint",
    ".pptx": "PowerPoint",
    ".xls": "Excel",
    ".xlsx": "Excel",
    ".txt": "Text",
    # media
    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".gif": "Images",
    ".mp3": "Music",
    ".wav": "Music",
    ".mp4": "Videos",
    ".mkv": "Videos",
    # installers / executables
    ".exe": "Installers",
    ".msi": "Installers",
    ".apk": "Installers",
    # compressed
    ".zip": "Archives",
    ".rar": "Archives",
    ".7z": "Archives",
}

def organize(folder: Path, categories: dict[str, str]) -> None:
    if not folder.exists():
        print(f"⚠️  Folder {folder} doesn’t exist.")
        return

    moved = 0
    for path in folder.iterdir():
        if path.is_file():
            ext = path.suffix.lower()
            # fall back to "Others" if extension unknown
            sub_folder_name = categories.get(ext, "Others")
            dest_folder = folder / sub_folder_name
            dest_folder.mkdir(exist_ok=True)

            try:
                shutil.move(str(path), dest_folder / path.name)
                moved += 1
            except shutil.Error as e:
                print(f"Skip {path.name}: {e}")

    print(f"✅ Finished. {moved} file(s) moved.")
    print(f"   Check inside: {folder}")

if __name__ == "__main__":
    organize(TARGET_DIR, CATEGORIES)
