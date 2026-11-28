from contact_manager.models import Contact

class ContactService:
    def __init__(self):
        self.contacts = {}  # Dictionary with email as key and Contact object as value

    def add_contact(self, name: str, email: str, phone: str, address: str) -> bool:
        if email in self.contacts:
            raise ValueError("A contact with this email already exists.")
        
        contact = Contact(name, email, phone, address)
        self.contacts[email] = contact
        return True

    def delete_contact(self, email: str) -> bool:
        if email in self.contacts:
            del self.contacts[email]
            return True
        return False

    def search_contacts(self, query: str):
        query = query.lower()
        results = []
        for contact in self.contacts.values():
            if query in contact.name.lower() or query in contact.email.lower() or query in contact.phone:
                results.append(contact)
        return results

    def list_contacts(self):
        return list(self.contacts.values())