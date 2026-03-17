#!/usr/bin/env python3

from pathlib import Path
import shutil

DOWNLOADS_DIR = Path.home() / "Downloads"

FILE_CATEGORIES = {
    "Images": {
        ".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".tif",
        ".webp", ".heic", ".svg", ".avif", ".ico"
    },
    "Videos": {
        ".mp4", ".mov", ".avi", ".mkv", ".wmv", ".flv", ".webm", ".m4v"
    },
    "PDF": {
        ".pdf"
    },
    "Excel": {
        ".xls", ".xlsx", ".xlsm", ".xlsb", ".csv"
    },
    "Documents": {
        ".txt", ".doc", ".docx", ".rtf", ".odt", ".pages",
        ".ppt", ".pptx", ".key", ".md"
    },
    "Zip": {
        ".zip", ".rar", ".7z", ".tar", ".gz", ".bz2", ".xz"
    },
    "Applications": {
        ".dmg", ".pkg", ".app", ".iso"
    },
    "Code files": {
        ".py", ".js", ".ts", ".tsx", ".jsx", ".html", ".css", ".scss",
        ".json", ".yml", ".yaml", ".xml", ".java", ".c", ".cpp", ".h",
        ".hpp", ".sh", ".bash", ".zsh", ".php", ".rb", ".go", ".rs", ".sql"
    }
}

OTHER_FOLDER = "Others"


def get_category(file_path: Path) -> str:
    ext = file_path.suffix.lower()
    for category, extensions in FILE_CATEGORIES.items():
        if ext in extensions:
            return category
    return OTHER_FOLDER


def get_unique_destination(destination: Path) -> Path:
    if not destination.exists():
        return destination

    stem = destination.stem
    suffix = destination.suffix
    parent = destination.parent
    counter = 1

    while True:
        new_destination = parent / f"{stem}_{counter}{suffix}"
        if not new_destination.exists():
            return new_destination
        counter += 1


def organise_downloads():
    if not DOWNLOADS_DIR.exists():
        print(f"Downloads folder not found: {DOWNLOADS_DIR}")
        return

    target_folders = list(FILE_CATEGORIES.keys()) + [OTHER_FOLDER]

    for folder_name in target_folders:
        (DOWNLOADS_DIR / folder_name).mkdir(exist_ok=True)

    moved_count = 0
    skipped_count = 0

    for item in DOWNLOADS_DIR.iterdir():
        if item.is_dir():
            skipped_count += 1
            continue

        category = get_category(item)
        destination = DOWNLOADS_DIR / category / item.name
        destination = get_unique_destination(destination)

        try:
            shutil.move(str(item), str(destination))
            print(f"Moved: {item.name} -> {category}/")
            moved_count += 1
        except Exception as e:
            print(f"Failed to move {item.name}: {e}")

    print("\nDone.")
    print(f"Files moved: {moved_count}")
    print(f"Folders skipped: {skipped_count}")


if __name__ == "__main__":
    organise_downloads()