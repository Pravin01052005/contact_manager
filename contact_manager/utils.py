import re

def validate_email(email: str) -> bool:
    """Validates email format using regex."""
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return bool(re.match(pattern, email))

def format_phone(phone: str) -> str:
    """Cleans and formats phone numbers."""
    digits = re.sub(r"\D", "", phone)
    if len(digits) >= 10:
        return f"+91-{digits[-10: -5]}-{digits[-5:]}"
    return phone