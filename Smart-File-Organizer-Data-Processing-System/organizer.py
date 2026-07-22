from pathlib import Path
from logger import SystemLogger

class FileOrganizer:
    EXTENSION_MAP = {
        "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"],
        "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx", ".csv", ".md"],
        "Archives": [".zip", ".tar", ".gz", ".rar", ".7z"],
        "Code": [".py", ".js", ".html", ".css", ".cpp", ".java", ".json", ".sql"],
        "Audio": [".mp3", ".wav", ".aac", ".flac"],
        "Video": [".mp4", ".mkv", ".avi", ".mov"]
    }

    @staticmethod
    def organize_by_extension(directory_path: Path) -> int:
        moved_count = 0
        try:
            for item in directory_path.iterdir():
                if item.is_file():
                    ext = item.suffix.lower()
                    target_category = "Others"

                    for category, exts in FileOrganizer.EXTENSION_MAP.items():
                        if ext in exts:
                            target_category = category
                            break

                    category_dir = directory_path / target_category
                    category_dir.mkdir(exist_ok=True)

                    destination = category_dir / item.name
                    # Handle name collision
                    if destination.exists():
                        destination = category_dir / f"{item.stem}_copy{item.suffix}"

                    item.rename(destination)
                    moved_count += 1

            SystemLogger.info(f"Organized {moved_count} files in {directory_path}")
            return moved_count
        except Exception as e:
            SystemLogger.error(f"Failed to organize directory: {e}")
            return 0