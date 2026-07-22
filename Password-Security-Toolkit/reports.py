import os
from config import EXPORT_DIR
from storage import PasswordStorage
from logger import ToolkitLogger

class ReportExporter:
    @staticmethod
    def export_report() -> str:
        try:
            vault = PasswordStorage.get_vault()
            filepath = os.path.join(EXPORT_DIR, "password_audit_report.txt")

            with open(filepath, "w", encoding="utf-8") as f:
                f.write("=== PASSWORD SECURITY TOOLKIT AUDIT REPORT ===\n\n")
                if not vault:
                    f.write("No credentials stored in vault.\n")
                else:
                    for idx, item in enumerate(vault, 1):
                        f.write(f"[{idx}] Service: {item['service']}\n")
                        f.write(f"    Username: {item['username']}\n")
                        f.write(f"    Password: {item['password']}\n")
                        f.write("-" * 40 + "\n")

            ToolkitLogger.info(f"Successfully exported report to {filepath}")
            return filepath
        except Exception as e:
            ToolkitLogger.error(f"Failed to export report: {e}")
            return ""