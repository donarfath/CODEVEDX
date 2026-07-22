import json
import os
import shutil
from datetime import datetime
from config import DB_FILE, BACKUP_DIR
from student import Student
from logger import SystemLogger

class Database:
    def __init__(self):
        self.db_file = DB_FILE
        self._initialize_db()

    def _initialize_db(self):
        if not os.path.exists(self.db_file):
            self.save_all({})
            SystemLogger.log_info("Created new database file.")

    def load_all(self) -> dict:
        try:
            if not os.path.exists(self.db_file):
                return {}
            with open(self.db_file, "r", encoding="utf-8") as f:
                data = json.loadf if hasattr(json, "loadf") else json.load(f)
                return {sid: Student.from_dict(sdata) for sid, sdata in data.items()}
        except Exception as e:
            SystemLogger.log_error(f"Error loading database: {e}")
            return {}

    def save_all(self, students: dict):
        try:
            data = {sid: student.to_dict() for sid, student in students.items()}
            with open(self.db_file, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=4)
        except Exception as e:
            SystemLogger.log_error(f"Error saving database: {e}")

    def backup_database(self) -> str:
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_filename = f"backup_students_{timestamp}.json"
            backup_path = os.path.join(BACKUP_DIR, backup_filename)
            shutil.copy2(self.db_file, backup_path)
            SystemLogger.log_info(f"Database backed up successfully to {backup_path}")
            return backup_path
        except Exception as e:
            SystemLogger.log_error(f"Failed to backup database: {e}")
            return ""