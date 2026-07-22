import csv
import os
from config import EXPORT_DIR
from logger import SystemLogger

class Reports:
    @staticmethod
    def export_to_csv(students: dict) -> str:
        try:
            filename = f"students_export_{os.path.basename(EXPORT_DIR)}.csv"
            # Using current timestamp for uniqueness
            from datetime import datetime
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filepath = os.path.join(EXPORT_DIR, f"students_{timestamp}.csv")

            with open(filepath, mode="w", newline="", encoding="utf-8") as csv_file:
                fieldnames = ["Student ID", "Name", "Age", "Gender", "Email", "Course", "GPA", "Attendance"]
                writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
                writer.writeheader()

                for student in students.values():
                    writer.writerow({
                        "Student ID": student.student_id,
                        "Name": student.name,
                        "Age": student.age,
                        "Gender": student.gender,
                        "Email": student.email,
                        "Course": student.course,
                        "GPA": student.gpa,
                        "Attendance": student.attendance
                    })

            SystemLogger.log_info(f"Students exported successfully to {filepath}")
            return filepath
        except Exception as e:
            SystemLogger.log_error(f"Failed to export CSV: {e}")
            return ""