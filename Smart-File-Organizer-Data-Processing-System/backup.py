import shutil
from pathlib import Path
from config import BACKUP_DIR
from logger import SystemLogger

class BackupManager:
    @staticmethod
    def create_backup(directory_path: Path) -> str:
        try:
            from datetime import datetime
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_name = f"backup_{directory_path.name}_{timestamp}"
            backup_path = BACKUP_DIR / backup_name

            shutil.copytree(directory_path, backup_path)
            SystemLogger.info(f"Created backup at {backup_path}")
            return str(backup_path)
        except Exception as e:
            SystemLogger.error(f"Backup creation failed: {e}")
            return ""

    @staticmethod
    def list_backups() -> list:
        try:
            return [d for d in BACKUP_DIR.iterdir() if d.is_dir()]
        except Exception:
            return []