import hashlib
from pathlib import Path
from logger import SystemLogger

class DuplicateFinder:
    @staticmethod
    def _get_file_hash(file_path: Path, chunk_size: int = 8192) -> str:
        hasher = hashlib.md5()
        try:
            with open(file_path, "rb") as f:
                while chunk := f.read(chunk_size):
                    hasher.update(chunk)
            return hasher.hexdigest()
        except Exception:
            return ""

    @staticmethod
    def find_duplicates(directory_path: Path) -> dict:
        hash_dict = {}
        duplicates = {}
        try:
            for item in directory_path.rglob("*"):
                if item.is_file():
                    file_hash = DuplicateFinder._get_file_hash(item)
                    if file_hash:
                        if file_hash in hash_dict:
                            if file_hash not in duplicates:
                                duplicates[file_hash] = [hash_dict[file_hash]]
                            duplicates[file_hash].append(item)
                        else:
                            hash_dict[file_hash] = item
            SystemLogger.info(f"Duplicate scan completed for {directory_path}")
            return duplicates
        except Exception as e:
            SystemLogger.error(f"Error finding duplicates: {e}")
            return {}