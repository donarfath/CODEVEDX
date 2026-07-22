import json
import os
from config import STORAGE_FILE
from logger import ToolkitLogger

class PasswordStorage:
    @staticmethod
    def load_data() -> dict:
        try:
            if not os.path.exists(STORAGE_FILE):
                return {"vault": []}
            with open(STORAGE_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            ToolkitLogger.error(f"Failed to load storage data: {e}")
            return {"vault": []}

    @staticmethod
    def save_password(service: str, username: str, password: str):
        try:
            data = PasswordStorage.load_data()
            entry = {
                "service": service,
                "username": username,
                "password": password
            }
            data["vault"].append(entry)
            with open(STORAGE_FILE, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=4)
            ToolkitLogger.info(f"Saved secure credentials for service: {service}")
            return True
        except Exception as e:
            ToolkitLogger.error(f"Failed to save credential: {e}")
            return False

    @staticmethod
    def get_vault() -> list:
        data = PasswordStorage.load_data()
        return data.get("vault", [])