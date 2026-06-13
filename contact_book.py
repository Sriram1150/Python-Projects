contact = {}

def show_menu():
    print("Contact Book Menu:")
    print("1. Add contact")
    print("2. Remove contact")
    print("3. View contacts")
    print("4. Exit")

def add_contact():
    name = input("Enter contact name: ")
    phone = input("Enter contact phone number: ")
    email = input("Enter contact email: ")
    address = input("Enter contact address: ")
    contact[name] = {"phone": phone, "email": email, "address": address}
    print(f"Contact {name} added with phone number {phone}.")

def remove_contact():
    name = input("Enter contact name to remove: ")
    if name in contact:
        del contact[name]
        print(f"Contact {name} removed.")
    else:
        print(f"Contact {name} not found.")

def view_contacts():
    if not contact:
        print("No contacts found.")
    else:
        print("Contacts:")
        for name, details in contact.items():
            print(f"Name: {name}, Phone: {details['phone']}, Email: {details['email']}, Address: {details['address']}")

while True:
    show_menu()
    choice = input("Enter your choice: ")
    
    if choice == '1':
        add_contact()
    elif choice == '2':
        remove_contact()
    elif choice == '3':
        view_contacts()
    elif choice == '4':
        print("Exiting the program. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")