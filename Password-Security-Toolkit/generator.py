import random
import string
from logger import ToolkitLogger

class PasswordGenerator:
    @staticmethod
    def generate_secure_password(length: int = 12, use_upper: bool = True, use_lower: bool = True, use_digits: bool = True, use_symbols: bool = True) -> str:
        char_pool = ""
        if use_upper:
            char_pool += string.ascii_uppercase
        if use_lower:
            char_pool += string.ascii_lowercase
        if use_digits:
            char_pool += string.digits
        if use_symbols:
            char_pool += string.punctuation

        if not char_pool:
            raise ValueError("At least one character set must be selected.")

        password = "".join(random.choice(char_pool) for _ in range(length))
        ToolkitLogger.info(f"Generated secure password of length {length}.")
        return password

    @staticmethod
    def generate_pin(length: int = 4) -> str:
        pin = "".join(random.choice(string.digits) for _ in range(length))
        ToolkitLogger.info(f"Generated secure PIN of length {length}.")
        return pin

    @staticmethod
    def generate_pronounceable(length: int = 8) -> str:
        consonants = "bcdfghjklmnpqrstvwxyz"
        vowels = "aeiou"
        password = ""
        for i in range(length):
            if i % 2 == 0:
                password += random.choice(consonants)
            else:
                password += random.choice(vowels)
        ToolkitLogger.info("Generated pronounceable password.")
        return password

    @staticmethod
    def generate_passphrase(num_words: int = 4) -> str:
        word_list = [
            "apple", "brave", "crane", "delta", "eagle", "frost", "grape", 
            "house", "ivory", "jumbo", "koala", "lemon", "mango", "noble", 
            "ocean", "prism", "queen", "radar", "solar", "tiger", "ultra"
        ]
        chosen = [random.choice(word_list) for _ in range(num_words)]
        passphrase = "-".join(chosen)
        ToolkitLogger.info(f"Generated passphrase with {num_words} words.")
        return passphrase