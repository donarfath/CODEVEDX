import os
from colorama import init, Fore, Style

# Initialize colorama
init(autoreset=True)

class TerminalUI:
    @staticmethod
    def clear_screen():
        os.system('cls' if os.name == 'nt' else 'clear')

    @staticmethod
    def print_header(title: str):
        TerminalUI.clear_screen()
        print(Fore.CYAN + Style.BRIGHT + "=" * 60)
        print(f"{title.center(60)}")
        print("=" * 60 + Style.RESET_ALL)

    @staticmethod
    def print_success(message: str):
        print(Fore.GREEN + f"[✔] {message}" + Style.RESET_ALL)

    @staticmethod
    def print_error(message: str):
        print(Fore.RED + f"[✘] {message}" + Style.RESET_ALL)

    @staticmethod
    def print_warning(message: str):
        print(Fore.YELLOW + f"[!] {message}" + Style.RESET_ALL)

    @staticmethod
    def print_info(message: str):
        print(Fore.BLUE + f"[ℹ] {message}" + Style.RESET_ALL)

    @staticmethod
    def get_input(prompt: str) -> str:
        return input(Fore.MAGENTA + f"{prompt}: " + Style.RESET_ALL).strip()

    @staticmethod
    def pause():
        input(Fore.YELLOW + "\nPress Enter to continue..." + Style.RESET_ALL)