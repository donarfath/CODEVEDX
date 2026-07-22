from pathlib import Path
from logger import SystemLogger

class FolderScanner:
    @staticmethod
    def scan_directory(directory_path: Path) -> dict:
        try:
            files_count = 0
            dirs_count = 0
            extensions = {}
            total_size = 0

            for item in directory_path.iterdir():
                if item.is_dir():
                    dirs_count += 1
                elif item.is_file():
                    files_count += 1
                    total_size += item.stat().st_size
                    ext = item.suffix.lower() or "no_extension"
                    extensions[ext] = extensions.get(ext, 0) + 1

            SystemLogger.info(f"Scanned directory successfully: {directory_path}")
            return {
                "files_count": files_count,
                "dirs_count": dirs_count,
                "extensions": extensions,
                "total_size_bytes": total_size
            }
        except Exception as e:
            SystemLogger.error(f"Error scanning directory {directory_path}: {e}")
            return {}