import re


class ValidationError(ValueError):
    """Custom exception for validation errors."""
    pass


def validate_email(email: str) -> str:
    if not email or not email.strip():
        raise ValidationError("Email cannot be empty.")

    email = email.strip()

    pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
    if not re.fullmatch(pattern, email):
        raise ValidationError("Invalid email address.")

    return email
import re
def validate_age(age: int) -> int:
    if not isinstance(age, int) or age <= 0 or age > 120:
        raise ValidationError("Age must be a positive integer between 1 and 120.")
    return age


def validate_marks(marks: float) -> float:
    if not isinstance(marks, (int, float)) or marks < 0 or marks > 100:
        raise ValidationError("Marks must be a number between 0 and 100.")
    return marks
