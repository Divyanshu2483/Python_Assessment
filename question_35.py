# Q35. Develop a contact management system using list and dictionary where users can add, update, search, and delete contacts.
class ContactManager:
    def __init__(self):
        self.contacts = {}

    def add_contact(self, name, phone):
        self.contacts[name] = phone
        print(f"Contact {name} added with phone number {phone}.")

    def update_contact(self, name, phone):
        if name in self.contacts:
            self.contacts[name] = phone
            print(f"Contact {name} updated with new phone number {phone}.")
        else:
            print("Contact not found.")

    def search_contact(self, name):
        return self.contacts.get(name, "Contact not found.")

    def delete_contact(self, name):
        if name in self.contacts:
            del self.contacts[name]
            print(f"Contact {name} deleted.")
        else:
            print("Contact not found.")
# Main program
contact_manager = ContactManager()
while True:
    print("\nMenu:")
    print("1. Add Contact")
    print("2. Update Contact")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")
    choice = input("Enter your choice (1-5): ")

    if choice == '1':
        name = input("Enter contact name: ")
        phone = input("Enter phone number: ")
        contact_manager.add_contact(name, phone)
    elif choice == '2':
        name = input("Enter contact name to update: ")
        phone = input("Enter new phone number: ")
        contact_manager.update_contact(name, phone)
    elif choice == '3':
        name = input("Enter contact name to search: ")
        result = contact_manager.search_contact(name)
        print(result)
    elif choice == '4':
        name = input("Enter contact name to delete: ")
        contact_manager.delete_contact(name)
    elif choice == '5':
        print("Exiting the application. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")  
#--------------------- output:---------------------
# Menu: 
# 1. Add Contact
# 2. Update Contact
# 3. Search Contact
# 4. Delete Contact
# 5. Exit
# Enter your choice (1-5): 1
# Enter contact name: John Doe
# Enter phone number: 123-456-7890
# Contact John Doe added with phone number 123-456-7890.
