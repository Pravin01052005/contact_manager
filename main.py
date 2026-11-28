from contact_manager.services import ContactService

def main():
    service = ContactService()
    
    while True:
        print("\n===============================")
        print("   📞 VIVA CONTACT MANAGER     ")
        print("===============================")
        print("1. Add New Contact")
        print("2. List All Contacts")
        print("3. Search Contact")
        print("4. Delete Contact")
        print("5. Exit")
        
        choice = input("Enter your choice (1-5): ").strip()
        
        if choice == "1":
            name = input("Enter Name: ").strip()
            email = input("Enter Email: ").strip()
            phone = input("Enter Phone Number: ").strip()
            address = input("Enter Address: ").strip()
            try:
                service.add_contact(name, email, phone, address)
                print("✅ Contact added successfully!")
            except ValueError as e:
                print(f"❌ Validation Error: {e}")
                
        elif choice == "2":
            contacts = service.list_contacts()
            if not contacts:
                print("📂 No contacts found in storage.")
            else:
                print(f"\n--- Total Contacts ({len(contacts)}) ---")
                for idx, c in enumerate(contacts, 1):
                    print(f"{idx}. {c}")
                    
        elif choice == "3":
            query = input("Enter name, email, or phone to search: ").strip()
            results = service.search_contacts(query)
            if not results:
                print("🔍 No matching contacts found.")
            else:
                print(f"\n--- Search Results ({len(results)}) ---")
                for c in results:
                    print(c)
                    
        elif choice == "4":
            email = input("Enter email of the contact to delete: ").strip()
            if service.delete_contact(email):
                print("🗑️ Contact deleted successfully!")
            else:
                print("❌ Contact with this email not found.")
                
        elif choice == "5":
            print("Exiting Contact Manager. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please enter a number between 1 and 5.")

if __name__ == "__main__":
    main()