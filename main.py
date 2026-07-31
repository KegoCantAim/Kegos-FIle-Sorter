import os
import shutil
from settings_manager import load_settings


def organize(folder=None, verbose=True):
    """Organize files. Reads default folder from settings if not given."""
    if folder is None:
        settings = load_settings()
        folder = settings.get("folder") or os.path.expanduser("~/Downloads")

    folder_map = {
        ".pdf":   "PDFs",
        ".exe":   "Executables",
        ".jpg":   "Images",
        ".jpeg":  "Images",
        ".png":   "Images",
        ".gif":   "Images",
        ".mp4":   "Videos",
        ".mov":   "Videos",
        ".mp3":   "Music",
        ".docx":  "Documents",
        ".xlsx":  "Spreadsheets",
        ".zip":   "Archives",
        ".rar":   "Archives",
    }

    moved, skipped = 0, 0

    for file in os.listdir(folder):
        full_path = os.path.join(folder, file)

        if os.path.isdir(full_path):
            continue

        ext = os.path.splitext(file)[1].lower()

        if ext in folder_map:
            target_folder = os.path.join(folder, folder_map[ext])
            os.makedirs(target_folder, exist_ok=True)

            destination = os.path.join(target_folder, file)

            if os.path.exists(destination):
                base, ext2 = os.path.splitext(file)
                counter = 1
                while os.path.exists(destination):
                    destination = os.path.join(
                        target_folder, f"{base}_{counter}{ext2}"
                    )
                    counter += 1

            shutil.move(full_path, destination)
            if verbose:
                print(f"Moved {file} → {folder_map[ext]}/")
            moved += 1
        else:
            skipped += 1

    if verbose:
        print(f"\n Done! Moved {moved} file(s), skipped {skipped}.")
    return moved


if __name__ == "__main__":
    organize()
