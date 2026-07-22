import sys
from pathlib import Path
from utils import TerminalUI
from scanner import FolderScanner
from organizer import FileOrganizer
from duplicate import DuplicateFinder
from reports import ReportGenerator
from backup import BackupManager
from config import ConfigManager, LOG_FILE
from logger import SystemLogger

class SmartFileOrganizerApp:
    def __init__(self):
        self.config = ConfigManager.load_config()

    def run(self):
        while True:
            TerminalUI.print_header("SMART FILE ORGANIZER & DATA PROCESSING SYSTEM")
            print(" 1. Scan Folder")
            print(" 2. Organize Files by Extension")
            print(" 3. Duplicate File Finder")
            print(" 4. Rename Files (Batch)")
            print(" 5. Search Files")
            print(" 6. File Statistics")
            print(" 7. Folder Size Analyzer")
            print(" 8. Export Text Report")
            print(" 9. Export CSV Report")
            print("10. Backup Files")
            print("11. Restore Backup")
            print("12. Activity Logs")
            print("13. Configuration Settings")
            print("14. Exit")
            print("-" * 65)

            choice = TerminalUI.prompt("Select an option (1-14)")

            if choice == "1":
                self.menu_scan()
            elif choice == "2":
                self.menu_organize()
            elif choice == "3":
                self.menu_duplicates()
            elif choice == "4":
                self.menu_rename()
            elif choice == "5":
                self.menu_search()
            elif choice == "6":
                self.menu_statistics()
            elif choice == "7":
                self.menu_size_analyzer()
            elif choice == "8":
                self.menu_export_text()
            elif choice == "9":
                self.menu_export_csv()
            elif choice == "10":
                self.menu_backup()
            elif choice == "11":
                self.menu_restore()
            elif choice == "12":
                self.menu_logs()
            elif choice == "13":
                self.menu_config()
            elif choice == "14":
                TerminalUI.info("Exiting application. Goodbye!")
                SystemLogger.info("Application closed.")
                sys.exit(0)
            else:
                TerminalUI.error("Invalid choice! Choose between 1 and 14.")
                TerminalUI.pause()

    def _get_target_dir(self) -> Path:
        path_str = TerminalUI.prompt(f"Enter target folder path [Default: {self.config['default_target_folder']}]")
        if not path_str:
            path_str = self.config['default_target_folder']
        return TerminalUI.validate_path(path_str)

    def menu_scan(self):
        TerminalUI.print_header("SCAN FOLDER")
        try:
            target = self._get_target_dir()
            stats = FolderScanner.scan_directory(target)
            print(f"\nDirectory Statistics for: {target}")
            print(f" Subdirectories : {stats['dirs_count']}")
            print(f" Total Files    : {stats['files_count']}")
            print(f" Total Size     : {stats['total_size_bytes'] / (1024*1024):.2f} MB")
            print("\nExtensions Breakdown:")
            for ext, count in stats['extensions'].items():
                print(f" - {ext}: {count} file(s)")
        except Exception as e:
            TerminalUI.error(f"Error: {e}")
        TerminalUI.pause()

    def menu_organize(self):
        TerminalUI.print_header("ORGANIZE FILES BY EXTENSION")
        try:
            target = self._get_target_dir()
            if self.config["auto_backup_on_organize"]:
                BackupManager.create_backup(target)
            count = FileOrganizer.organize_by_extension(target)
            TerminalUI.success(f"Successfully organized {count} files!")
        except Exception as e:
            TerminalUI.error(f"Error: {e}")
        TerminalUI.pause()

    def menu_duplicates(self):
        TerminalUI.print_header("DUPLICATE FILE FINDER")
        try:
            target = self._get_target_dir()
            dups = DuplicateFinder.find_duplicates(target)
            if not dups:
                TerminalUI.success("No duplicate files found.")
            else:
                TerminalUI.warning(f"Found {len(dups)} set(s) of duplicate files:")
                for h, paths in dups.items():
                    print(f"\nHash: {h}")
                    for p in paths:
                        print(f" - {p}")
        except Exception as e:
            TerminalUI.error(f"Error: {e}")
        TerminalUI.pause()

    def menu_rename(self):
        TerminalUI.print_header("BATCH RENAME FILES")
        try:
            target = self._get_target_dir()
            prefix = TerminalUI.prompt("Enter new prefix for files")
            count = 1
            for item in target.iterdir():
                if item.is_file():
                    new_name = f"{prefix}_{count}{item.suffix}"
                    item.rename(target / new_name)
                    count += 1
            TerminalUI.success(f"Renamed {count - 1} files successfully!")
        except Exception as e:
            TerminalUI.error(f"Error: {e}")
        TerminalUI.pause()

    def menu_search(self):
        TerminalUI.print_header("SEARCH FILES")
        try:
            target = self._get_target_dir()
            pattern = TerminalUI.prompt("Enter search pattern (e.g. *.txt or report)")
            matches = list(target.rglob(pattern))
            if not matches:
                TerminalUI.warning("No matching files found.")
            else:
                TerminalUI.success(f"Found {len(matches)} match(es):")
                for m in matches:
                    print(f" - {m.resolve()}")
        except Exception as e:
            TerminalUI.error(f"Error: {e}")
        TerminalUI.pause()

    def menu_statistics(self):
        self.menu_scan()

    def menu_size_analyzer(self):
        TerminalUI.print_header("FOLDER SIZE ANALYZER")
        try:
            target = self._get_target_dir()
            total_size = sum(f.stat().st_size for f in target.rglob("*") if f.is_file())
            TerminalUI.success(f"Total folder size: {total_size / (1024*1024):.2f} MB")
        except Exception as e:
            TerminalUI.error(f"Error: {e}")
        TerminalUI.pause()

    def menu_export_text(self):
        TerminalUI.print_header("EXPORT TEXT REPORT")
        try:
            target = self._get_target_dir()
            stats = FolderScanner.scan_directory(target)
            report_path = Path("exports/summary_report.txt")
            report_path.parent.mkdir(exist_ok=True)
            with open(report_path, "w", encoding="utf-8") as f:
                f.write(f"Folder Summary Report: {target}\n")
                f.write(f"Total Files: {stats['files_count']}\n")
                f.write(f"Total Size: {stats['total_size_bytes']} bytes\n")
            TerminalUI.success(f"Text report saved to {report_path.resolve()}")
        except Exception as e:
            TerminalUI.error(f"Error: {e}")
        TerminalUI.pause()

    def menu_export_csv(self):
        TerminalUI.print_header("EXPORT CSV REPORT")
        try:
            target = self._get_target_dir()
            path = ReportGenerator.export_csv_report(target)
            if path:
                TerminalUI.success(f"CSV report exported to:\n{path}")
            else:
                TerminalUI.error("Export failed.")
        except Exception as e:
            TerminalUI.error(f"Error: {e}")
        TerminalUI.pause()

    def menu_backup(self):
        TerminalUI.print_header("BACKUP FILES")
        try:
            target = self._get_target_dir()
            path = BackupManager.create_backup(target)
            if path:
                TerminalUI.success(f"Backup created at:\n{path}")
            else:
                TerminalUI.error("Backup failed.")
        except Exception as e:
            TerminalUI.error(f"Error: {e}")
        TerminalUI.pause()

    def menu_restore(self):
        TerminalUI.print_header("RESTORE BACKUP")
        try:
            backups = BackupManager.list_backups()
            if not backups:
                TerminalUI.warning("No backups available.")
            else:
                for idx, b in enumerate(backups, 1):
                    print(f" {idx}. {b.name}")
                choice = int(TerminalUI.prompt("Select backup number to restore")) - 1
                if 0 <= choice < len(backups):
                    selected = backups[choice]
                    target = self._get_target_dir()
                    import shutil
                    shutil.copytree(selected, target, dirs_exist_ok=True)
                    TerminalUI.success("Backup restored successfully!")
                else:
                    TerminalUI.error("Invalid selection.")
        except Exception as e:
            TerminalUI.error(f"Error: {e}")
        TerminalUI.pause()

    def menu_logs(self):
        TerminalUI.print_header("SYSTEM ACTIVITY LOGS")
        try:
            if LOG_FILE.exists():
                with open(LOG_FILE, "r", encoding="utf-8") as f:
                    lines = f.readlines()
                    for line in lines[-15:]:
                        print(line.strip())
            else:
                TerminalUI.warning("No logs found.")
        except Exception as e:
            TerminalUI.error(f"Error reading logs: {e}")
        TerminalUI.pause()

    def menu_config(self):
        TerminalUI.print_header("CONFIGURATION SETTINGS")
        print(f"Current Target Folder: {self.config['default_target_folder']}")
        new_path = TerminalUI.prompt("Enter new default target folder (or leave blank to skip)")
        if new_path:
            self.config['default_target_folder'] = new_path
            ConfigManager.save_config(self.config)
            TerminalUI.success("Configuration updated successfully!")
        TerminalUI.pause()

if __name__ == "__main__":
    app = SmartFileOrganizerApp()
    app.run()