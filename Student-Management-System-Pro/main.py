import sys
from auth import Authentication
from database import Database
from student import Student
from reports import Reports
from utils import TerminalUI
from logger import SystemLogger
from config import LOG_FILE

class StudentManagementSystem:
    def __init__(self):
        self.auth = Authentication()
        self.db = Database()
        self.students = self.db.load_all()

    def run(self):
        TerminalUI.print_header("STUDENT MANAGEMENT SYSTEM PRO")
        print("Please authenticate to proceed.")
        
        username = TerminalUI.get_input("Admin Username")
        password = TerminalUI.get_input("Admin Password")

        if not self.auth.authenticate(username, password):
            TerminalUI.print_error("Invalid credentials! Access Denied.")
            SystemLogger.log_error("Application terminated due to invalid login.")
            sys.exit(1)

        TerminalUI.print_success("Login Successful!")
        TerminalUI.pause()

        while True:
            self.main_menu()

    def main_menu(self):
        TerminalUI.print_header("DASHBOARD / MAIN MENU")
        print(" 1. Add Student")
        print(" 2. View All Students")
        print(" 3. Search Student")
        print(" 4. Update Student")
        print(" 5. Delete Student")
        print(" 6. Attendance Management")
        print(" 7. GPA Calculator")
        print(" 8. Subject Marks Management")
        print(" 9. Student Statistics")
        print("10. Export to CSV")
        print("11. Backup Database")
        print("12. View Activity Logs")
        print("13. Exit")
        print("-" * 60)

        choice = TerminalUI.get_input("Select an option (1-13)")

        if choice == "1":
            self.add_student()
        elif choice == "2":
            self.view_students()
        elif choice == "3":
            self.search_student()
        elif choice == "4":
            self.update_student()
        elif choice == "5":
            self.delete_student()
        elif choice == "6":
            self.manage_attendance()
        elif choice == "7":
            self.calculate_gpa()
        elif choice == "8":
            self.manage_marks()
        elif choice == "9":
            self.view_statistics()
        elif choice == "10":
            self.export_csv()
        elif choice == "11":
            self.backup_db()
        elif choice == "12":
            self.view_logs()
        elif choice == "13":
            TerminalUI.print_info("Thank you for using Student Management System Pro. Goodbye!")
            SystemLogger.log_info("Application closed by user.")
            sys.exit(0)
        else:
            TerminalUI.print_error("Invalid choice! Please select a valid number between 1 and 13.")
            TerminalUI.pause()

    def add_student(self):
        TerminalUI.print_header("ADD NEW STUDENT")
        sid = TerminalUI.get_input("Enter Student ID")
        if not sid:
            TerminalUI.print_error("Student ID cannot be empty.")
            TerminalUI.pause()
            return
        if sid in self.students:
            TerminalUI.print_error(f"Student with ID '{sid}' already exists.")
            TerminalUI.pause()
            return

        name = TerminalUI.get_input("Enter Full Name")
        try:
            age = int(TerminalUI.get_input("Enter Age"))
        except ValueError:
            TerminalUI.print_error("Invalid age format. Must be an integer.")
            TerminalUI.pause()
            return

        gender = TerminalUI.get_input("Enter Gender (Male/Female/Other)")
        email = TerminalUI.get_input("Enter Email Address")
        course = TerminalUI.get_input("Enter Course Enrolled")

        new_student = Student(student_id=sid, name=name, age=age, gender=gender, email=email, course=course)
        self.students[sid] = new_student
        self.db.save_all(self.students)

        SystemLogger.log_info(f"Added new student: {sid} - {name}")
        TerminalUI.print_success(f"Student '{name}' added successfully!")
        TerminalUI.pause()

    def view_students(self):
        TerminalUI.print_header("ALL STUDENTS RECORD")
        if not self.students:
            TerminalUI.print_warning("No student records found.")
        else:
            print(f"{'ID':<10} | {'Name':<20} | {'Age':<5} | {'Course':<15} | {'GPA':<5} | {'Attendance':<10}")
            print("-" * 75)
            for s in self.students.values():
                print(f"{s.student_id:<10} | {s.name:<20} | {s.age:<5} | {s.course:<15} | {s.gpa:<5.2f} | {s.attendance:<10.1f}%")
        TerminalUI.pause()

    def search_student(self):
        TerminalUI.print_header("SEARCH STUDENT")
        sid = TerminalUI.get_input("Enter Student ID to search")
        if sid in self.students:
            s = self.students[sid]
            print(f"\n[Found Student Details]")
            print(f"ID         : {s.student_id}")
            print(f"Name       : {s.name}")
            print(f"Age        : {s.age}")
            print(f"Gender     : {s.gender}")
            print(f"Email      : {s.email}")
            print(f"Course     : {s.course}")
            print(f"GPA        : {s.gpa}")
            print(f"Attendance : {s.attendance}%")
            print(f"Marks      : {s.marks}")
        else:
            TerminalUI.print_error(f"Student with ID '{sid}' not found.")
        TerminalUI.pause()

    def update_student(self):
        TerminalUI.print_header("UPDATE STUDENT RECORD")
        sid = TerminalUI.get_input("Enter Student ID to update")
        if sid not in self.students:
            TerminalUI.print_error(f"Student with ID '{sid}' not found.")
            TerminalUI.pause()
            return

        s = self.students[sid]
        print(f"Updating details for {s.name}. Leave blank to keep existing value.")

        name = TerminalUI.get_input(f"New Name [{s.name}]")
        if name: s.name = name

        age_str = TerminalUI.get_input(f"New Age [{s.age}]")
        if age_str:
            try:
                s.age = int(age_str)
            except ValueError:
                TerminalUI.print_warning("Invalid age input. Keeping old value.")

        course = TerminalUI.get_input(f"New Course [{s.course}]")
        if course: s.course = course

        email = TerminalUI.get_input(f"New Email [{s.email}]")
        if email: s.email = email

        self.db.save_all(self.students)
        SystemLogger.log_info(f"Updated student record: {sid}")
        TerminalUI.print_success("Student record updated successfully!")
        TerminalUI.pause()

    def delete_student(self):
        TerminalUI.print_header("DELETE STUDENT")
        sid = TerminalUI.get_input("Enter Student ID to delete")
        if sid not in self.students:
            TerminalUI.print_error(f"Student with ID '{sid}' not found.")
            TerminalUI.pause()
            return

        confirm = TerminalUI.get_input(f"Are you sure you want to delete {self.students[sid].name}? (y/n)").lower()
        if confirm == 'y':
            del self.students[sid]
            self.db.save_all(self.students)
            SystemLogger.log_info(f"Deleted student: {sid}")
            TerminalUI.print_success("Student deleted successfully!")
        else:
            TerminalUI.print_info("Deletion cancelled.")
        TerminalUI.pause()

    def manage_attendance(self):
        TerminalUI.print_header("ATTENDANCE MANAGEMENT")
        sid = TerminalUI.get_input("Enter Student ID")
        if sid not in self.students:
            TerminalUI.print_error("Student not found.")
            TerminalUI.pause()
            return

        s = self.students[sid]
        print(f"Current Attendance for {s.name}: {s.attendance}%")
        try:
            att = float(TerminalUI.get_input("Enter new attendance percentage (0-100)"))
            if 0 <= att <= 100:
                s.attendance = att
                self.db.save_all(self.students)
                SystemLogger.log_info(f"Updated attendance for {sid} to {att}%")
                TerminalUI.print_success("Attendance updated successfully!")
            else:
                TerminalUI.print_error("Percentage must be between 0 and 100.")
        except ValueError:
            TerminalUI.print_error("Invalid input. Must be a number.")
        TerminalUI.pause()

    def calculate_gpa(self):
        TerminalUI.print_header("GPA CALCULATOR")
        sid = TerminalUI.get_input("Enter Student ID")
        if sid not in self.students:
            TerminalUI.print_error("Student not found.")
            TerminalUI.pause()
            return

        s = self.students[sid]
        try:
            gpa = float(TerminalUI.get_input(f"Enter new GPA for {s.name} (0.0 - 4.0)"))
            if 0.0 <= gpa <= 4.0:
                s.gpa = gpa
                self.db.save_all(self.students)
                SystemLogger.log_info(f"Updated GPA for {sid} to {gpa}")
                TerminalUI.print_success("GPA updated successfully!")
            else:
                TerminalUI.print_error("GPA must be between 0.0 and 4.0.")
        except ValueError:
            TerminalUI.print_error("Invalid GPA format.")
        TerminalUI.pause()

    def manage_marks(self):
        TerminalUI.print_header("SUBJECT MARKS MANAGEMENT")
        sid = TerminalUI.get_input("Enter Student ID")
        if sid not in self.students:
            TerminalUI.print_error("Student not found.")
            TerminalUI.pause()
            return

        s = self.students[sid]
        print(f"Current Marks: {s.marks}")
        sub = TerminalUI.get_input("Enter Subject Name")
        if not sub:
            TerminalUI.pause()
            return
        try:
            mark = float(TerminalUI.get_input(f"Enter marks for {sub}"))
            s.marks[sub] = mark
            self.db.save_all(self.students)
            SystemLogger.log_info(f"Added marks for student {sid}: {sub} = {mark}")
            TerminalUI.print_success("Subject marks updated successfully!")
        except ValueError:
            TerminalUI.print_error("Invalid marks format.")
        TerminalUI.pause()

    def view_statistics(self):
        TerminalUI.print_header("STUDENT STATISTICS")
        total = len(self.students)
        if total == 0:
            TerminalUI.print_warning("No data available for statistics.")
        else:
            total_gpa = sum(s.gpa for s in self.students.values())
            avg_gpa = total_gpa / total
            total_att = sum(s.attendance for s in self.students.values())
            avg_att = total_att / total

            print(f"Total Students Registered : {total}")
            print(f"Class Average GPA         : {avg_gpa:.2f}")
            print(f"Class Average Attendance  : {avg_att:.1f}%")
        TerminalUI.pause()

    def export_csv(self):
        TerminalUI.print_header("EXPORT DATA TO CSV")
        path = Reports.export_to_csv(self.students)
        if path:
            TerminalUI.print_success(f"Data exported successfully to:\n{path}")
        else:
            TerminalUI.print_error("Failed to export data.")
        TerminalUI.pause()

    def backup_db(self):
        TerminalUI.print_header("DATABASE BACKUP")
        path = self.db.backup_database()
        if path:
            TerminalUI.print_success(f"Backup created successfully at:\n{path}")
        else:
            TerminalUI.print_error("Database backup failed.")
        TerminalUI.pause()

    def view_logs(self):
        TerminalUI.print_header("SYSTEM ACTIVITY LOGS")
        try:
            if os.path.exists(LOG_FILE):
                with open(LOG_FILE, "r", encoding="utf-8") as f:
                    lines = f.readlines()
                    for line in lines[-15:]: # Show last 15 logs
                        print(line.strip())
            else:
                TerminalUI.print_warning("No logs found.")
        except Exception as e:
            TerminalUI.print_error(f"Could not read logs: {e}")
        TerminalUI.pause()

if __name__ == "__main__":
    app = StudentManagementSystem()
    app.run()