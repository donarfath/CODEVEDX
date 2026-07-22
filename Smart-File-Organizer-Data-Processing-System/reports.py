import csv
from pathlib import Path
from config import EXPORT_DIR
from logger import SystemLogger

class ReportGenerator:
    @staticmethod
    def export_csv_report(directory_path: Path) -> str:
        try:
            filepath = EXPORT_DIR / "file_inventory_report.csv"
            with open(filepath, mode="w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["File Name", "Extension", "Size (Bytes)", "Parent Directory", "Absolute Path"])

                for item in directory_path.rglob("*"):
                    if item.is_file():
                        writer.writerow([
                            item.name,
                            item.suffix,
                            item.stat().st_size,
                            item.parent.name,
                            str(item.resolve())
                        ])

            SystemLogger.info(f"CSV report exported to {filepath}")
            return str(filepath)
        except Exception as e:
            SystemLogger.error(f"Failed to generate CSV report: {e}")
            return ""