import sys
from utils import TerminalUI
from generator import PasswordGenerator
from checker import PasswordChecker
from storage import PasswordStorage
from reports import ReportExporter
from logger import ToolkitLogger
from config import LOG_FILE

class PasswordSecurityToolkitApp:
    def __init__(self):
        self.session_history = []

    def run(self):
        while True:
            TerminalUI.print_header("PASSWORD SECURITY TOOLKIT")
            print(" 1. Secure Password Generator")
            print(" 2. Password Strength Checker")
            print(" 3. Password History (Session)")
            print(" 4. Save Passwords Securely")
            print(" 5. Password Analyzer")
            print(" 6. Entropy Calculator")
            print(" 7. Pronounceable Password Generator")
            print(" 8. PIN Generator")
            print(" 9. Passphrase Generator")
            print("10. Export Password Report")
            print("11. Password Tips")
            print("12. Activity Logs")
            print("13. Exit")
            print("-" * 65)

            choice = TerminalUI.prompt("Select an option (1-13)")

            if choice == "1":
                self.menu_generate_password()
            elif choice == "2":
                self.menu_check_strength()
            elif choice == "3":
                self.menu_history()
            elif choice == "4":
                self.menu_save_password()
            elif choice == "5":
                self.menu_analyzer()
            elif choice == "6":
                self.menu_entropy()
            elif choice == "7":
                self.menu_pronounceable()
            elif choice == "8":
                self.menu_pin()
            elif choice == "9":
                self.menu_passphrase()
            elif choice == "10":
                self.menu_export()
            elif choice == "11":
                self.menu_tips()
            elif choice == "12":
                self.menu_logs()
            elif choice == "13":
                TerminalUI.info("Exiting Password Security Toolkit. Stay secure!")
                ToolkitLogger.info("Toolkit session terminated.")
                sys.exit(0)
            else:
                TerminalUI.error("Invalid choice! Choose a number from 1 to 13.")
                TerminalUI.pause()

    def menu_generate_password(self):
        TerminalUI.print_header("SECURE PASSWORD GENERATOR")
        try:
            length_str = TerminalUI.prompt("Enter length (default 12)")
            length = int(length_str) if length_str else 12
            pwd = PasswordGenerator.generate_secure_password(length=length)
            self.session_history.append(pwd)
            TerminalUI.success(f"Generated Password: {pwd}")
        except Exception as e:
            TerminalUI.error(f"Error: {e}")
        TerminalUI.pause()

    def menu_check_strength(self):
        TerminalUI.print_header("PASSWORD STRENGTH CHECKER")
        pwd = TerminalUI.prompt("Enter password to evaluate")
        if not pwd:
            TerminalUI.error("Password cannot be empty.")
        else:
            res = PasswordChecker.check_strength(pwd)
            print(f"\nRating     : {res['rating']}")
            print(f"Score      : {res['score']}/6")
            print(f"Entropy    : {res['entropy']} bits")
            if res['feedback']:
                print("\nFeedback:")
                for fb in res['feedback']:
                    print(f" - {fb}")
        TerminalUI.pause()

    def menu_history(self):
        TerminalUI.print_header("SESSION PASSWORD HISTORY")
        if not self.session_history:
            TerminalUI.warning("No passwords generated in this session yet.")
        else:
            for idx, pwd in enumerate(self.session_history, 1):
                print(f" {idx}. {pwd}")
        TerminalUI.pause()

    def menu_save_password(self):
        TerminalUI.print_header("SAVE PASSWORD SECURELY")
        service = TerminalUI.prompt("Enter Service Name (e.g. Gmail)")
        username = TerminalUI.prompt("Enter Username / Email")
        password = TerminalUI.prompt("Enter Password")

        if not service or not username or not password:
            TerminalUI.error("All fields are required.")
        else:
            if PasswordStorage.save_password(service, username, password):
                TerminalUI.success("Credentials saved to vault successfully!")
            else:
                TerminalUI.error("Failed to save credentials.")
        TerminalUI.pause()

    def menu_analyzer(self):
        TerminalUI.print_header("PASSWORD ANALYZER")
        pwd = TerminalUI.prompt("Enter password to analyze")
        if pwd:
            res = PasswordChecker.check_strength(pwd)
            print(f"\nDetailed Analysis:")
            print(f" Length     : {len(pwd)}")
            print(f" Complexity : {res['rating']}")
            print(f" Entropy    : {res['entropy']} bits")
        TerminalUI.pause()

    def menu_entropy(self):
        TerminalUI.print_header("ENTROPY CALCULATOR")
        pwd = TerminalUI.prompt("Enter password")
        if pwd:
            ent = PasswordChecker.check_strength(pwd)['entropy']
            TerminalUI.success(f"Calculated Entropy: {ent} bits")
        TerminalUI.pause()

    def menu_pronounceable(self):
        TerminalUI.print_header("PRONOUNCEABLE PASSWORD GENERATOR")
        pwd = PasswordGenerator.generate_pronounceable()
        self.session_history.append(pwd)
        TerminalUI.success(f"Generated Pronounceable Password: {pwd}")
        TerminalUI.pause()

    def menu_pin(self):
        TerminalUI.print_header("PIN GENERATOR")
        length_str = TerminalUI.prompt("Enter PIN length (default 4)")
        length = int(length_str) if length_str else 4
        pin = PasswordGenerator.generate_pin(length=length)
        self.session_history.append(pin)
        TerminalUI.success(f"Generated PIN: {pin}")
        TerminalUI.pause()

    def menu_passphrase(self):
        TerminalUI.print_header("PASSPHRASE GENERATOR")
        words_str = TerminalUI.prompt("Enter number of words (default 4)")
        words = int(words_str) if words_str else 4
        phrase = PasswordGenerator.generate_passphrase(num_words=words)
        self.session_history.append(phrase)
        TerminalUI.success(f"Generated Passphrase: {phrase}")
        TerminalUI.pause()

    def menu_export(self):
        TerminalUI.print_header("EXPORT PASSWORD REPORT")
        path = ReportExporter.export_report()
        if path:
            TerminalUI.success(f"Report exported successfully to:\n{path}")
        else:
            TerminalUI.error("Export failed.")
        TerminalUI.pause()

    def menu_tips(self):
        TerminalUI.print_header("PASSWORD BEST PRACTICES")
        print(" 1. Use at least 12 characters for critical accounts.")
        print(" 2. Never reuse passwords across multiple services.")
        print(" 3. Combine uppercase, lowercase, numbers, and symbols.")
        print(" 4. Use passphrases for memorable yet strong security.")
        print(" 5. Enable Multi-Factor Authentication (MFA) everywhere.")
        TerminalUI.pause()

    def menu_logs(self):
        TerminalUI.print_header("SYSTEM ACTIVITY LOGS")
        try:
            if os.path.exists(LOG_FILE):
                with open(LOG_FILE, "r", encoding="utf-8") as f:
                    lines = f.readlines()
                    for line in lines[-15:]:
                        print(line.strip())
            else:
                TerminalUI.warning("No logs recorded yet.")
        except Exception as e:
            TerminalUI.error(f"Error reading logs: {e}")
        TerminalUI.pause()

if __name__ == "__main__":
    app = PasswordSecurityToolkitApp()
    app.run()