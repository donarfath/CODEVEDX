from entropy import EntropyCalculator
from logger import ToolkitLogger

class PasswordChecker:
    @staticmethod
    def check_strength(password: str) -> dict:
        length = len(password)
        has_lower = any(c.islower() for c in password)
        has_upper = any(c.isupper() for c in password)
        has_digit = any(c.isdigit() for c in password)
        has_symbol = any(not c.isalnum() for c in password)
        entropy = EntropyCalculator.calculate_entropy(password)

        score = 0
        feedback = []

        if length >= 12:
            score += 2
        elif length >= 8:
            score += 1
        else:
            feedback.append("Password is too short (minimum recommended is 12 characters).")

        if has_lower:
            score += 1
        else:
            feedback.append("Add lowercase letters.")

        if has_upper:
            score += 1
        else:
            feedback.append("Add uppercase letters.")

        if has_digit:
            score += 1
        else:
            feedback.append("Add numbers/digits.")

        if has_symbol:
            score += 1
        else:
            feedback.append("Add special symbols/characters.")

        if score >= 6:
            rating = "Very Strong"
        elif score >= 5:
            rating = "Strong"
        elif score >= 3:
            rating = "Moderate"
        else:
            rating = "Weak"

        ToolkitLogger.info(f"Evaluated password strength: {rating}")
        return {
            "score": score,
            "rating": rating,
            "entropy": entropy,
            "feedback": feedback
        }