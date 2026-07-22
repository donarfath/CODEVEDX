import os

# Base Directory Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
BACKUP_DIR = os.path.join(BASE_DIR, "backups")
EXPORT_DIR = os.path.join(BASE_DIR, "exports")
LOG_DIR = os.path.join(BASE_DIR, "logs")

# File Paths
DB_FILE = os.path.join(DATA_DIR, "students.json")
LOG_FILE = os.path.join(LOG_DIR, "system.log")

# Ensure required directories exist
for directory in [DATA_DIR, BACKUP_DIR, EXPORT_DIR, LOG_DIR]:
    os.makedirs(directory, exist_ok=True)

# Default Credentials
DEFAULT_ADMIN_USER = "admin"
DEFAULT_ADMIN_PASS = "admin123"