from config import DEFAULT_ADMIN_USER, DEFAULT_ADMIN_PASS
from logger import SystemLogger

class Authentication:
    def __init__(self):
        self.username = DEFAULT_ADMIN_USER
        self.password = DEFAULT_ADMIN_PASS

    def authenticate(self, username: str, password: str) -> bool:
        if username == self.username and password == self.password:
            SystemLogger.log_info(f"Admin '{username}' logged in successfully.")
            return True
        else:
            SystemLogger.log_warning(f"Failed login attempt for username: '{username}'")
            return False