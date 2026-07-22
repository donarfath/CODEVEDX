import os
from colorama import init, Fore, Style

init(autoreset=True)

class TerminalUI:
    @staticmethod
    def clear_screen():
        os.system('cls' if os.name == 'nt' else 'clear')

    @staticmethod
    def print_header(title: str):
        TerminalUI.clear_screen()
        print(Fore.CYAN + Style.BRIGHT + "=" * 65)
        print(f"{title.center(65)}")
        print("=" * 65 + Style.RESET_ALL)

    @staticmethod
    def success(message: str):
        print(Fore.GREEN + f"[✔] {message}" + Style.RESET_ALL)

    @staticmethod
    def error(message: str):
        print(Fore.RED + f"[✘] {message}" + Style.RESET_ALL)

    @staticmethod
    def warning(message: str):
        print(Fore.YELLOW + f"[!] {message}" + Style.RESET_ALL)

    @staticmethod
    def info(message: str):
        print(Fore.BLUE + f"[ℹ] {message}" + Style.RESET_ALL)

    @staticmethod
    def prompt(text: str) -> str:
        return input(Fore.MAGENTA + f"{text}: " + Style.RESET_ALL).strip()

    @staticmethod
    def pause():
        input(Fore.YELLOW + "\nPress Enter to continue..." + Style.RESET_ALL)