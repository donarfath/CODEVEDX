import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
EXPORT_DIR = BASE_DIR / "exports"
BACKUP_DIR = BASE_DIR / "backups"
LOG_DIR = BASE_DIR / "logs"

CONFIG_FILE = DATA_DIR / "config.json"
LOG_FILE = LOG_DIR / "system.log"

# Ensure directories exist
for directory in [DATA_DIR, EXPORT_DIR, BACKUP_DIR, LOG_DIR]:
    directory.mkdir(parents=True, exist_ok=True)

class ConfigManager:
    DEFAULT_CONFIG = {
        "default_target_folder": str(BASE_DIR),
        "hash_algorithm": "md5",
        "auto_backup_on_organize": True
    }

    @classmethod
    def load_config(cls) -> dict:
        try:
            if not CONFIG_FILE.exists():
                cls.save_config(cls.DEFAULT_CONFIG)
                return cls.DEFAULT_CONFIG
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return cls.DEFAULT_CONFIG

    @classmethod
    def save_config(cls, config_data: dict):
        try:
            with open(CONFIG_FILE, "w", encoding="utf-8") as f:
                json.dump(config_data, f, indent=4)
        except Exception:
            pass