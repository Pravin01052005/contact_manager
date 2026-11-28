from contact_manager.utils import validate_email, format_phone

class Contact:
    def __init__(self, name: str, email: str, phone: str, address: str):
        if not validate_email(email):
            raise ValueError(f"Invalid email format: '{email}'")
        
        digits = "".join(filter(str.isdigit, phone))
        if len(digits) < 10:
            raise ValueError(f"Phone number must contain at least 10 digits: '{phone}'")
        
        self.name = name
        self.email = email
        self.phone = format_phone(phone)
        self.address = address

    def __str__(self):
        return f"👤 Name: {self.name} | ✉️ Email: {self.email} | 📞 Phone: {self.phone} | 📍 Address: {self.address}"