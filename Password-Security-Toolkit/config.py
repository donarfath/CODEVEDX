import os

# Base paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
LOG_DIR = os.path.join(BASE_DIR, "logs")
EXPORT_DIR = os.path.join(BASE_DIR, "exports")

# Specific files
STORAGE_FILE = os.path.join(DATA_DIR, "passwords.json")
LOG_FILE = os.path.join(LOG_DIR, "toolkit.log")

# Ensure required directories exist
for directory in [DATA_DIR, LOG_DIR, EXPORT_DIR]:
    os.makedirs(directory, exist_ok=True)