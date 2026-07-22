import logging
import os
from config import LOG_FILE

class SystemLogger:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(SystemLogger, cls).__new__(cls)
            cls._instance._initialize_logger()
        return cls._instance

    def _initialize_logger(self):
        self.logger = logging.getLogger("SMS_Pro_Logger")
        self.logger.setLevel(logging.INFO)

        if not self.logger.handlers:
            file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
            formatter = logging.Formatter(
                "%(asctime)s - %(levelname)s - [%(filename)s:%(lineno)d] - %(message)s"
            )
            file_handler.setFormatter(formatter)
            self.logger.addHandler(file_handler)

    @classmethod
    def log_info(cls, message: str):
        instance = cls()
        instance.logger.info(message)

    @classmethod
    def log_error(cls, message: str):
        instance = cls()
        instance.logger.error(message)

    @classmethod
    def log_warning(cls, message: str):
        instance = cls()
        instance.logger.warning(message)