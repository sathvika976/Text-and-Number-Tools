
import json
import os

FILE_NAME = "contacts.json"


# Function 1: Load contacts from JSON
def load_contacts():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r") as file:
            contacts = json.load(file)

            if isinstance(contacts, list):
                return contacts

            return []

    except (json.JSONDecodeError, OSError):
        return []


# Function 2: Save contacts to JSON
def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)


# Function 3: Add a contact
def add_contact(contacts):
    print("\n--- Add Contact ---")

    name = input("Enter name: ").strip()
    phone = input("Enter phone number: ").strip()
    email = input("Enter email: ").strip()

    if not name or not phone:
        print("Name and phone number are required!")
        return

    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }

    contacts.append(contact)
    save_contacts(contacts)

    print("Contact added successfully!")


# Function 4: List all contacts
def list_contacts(contacts):
    print("\n--- Contact List ---")

    if not contacts:
        print("No contacts found.")
        return

    for index, contact in enumerate(contacts, start=1):
        print(f"\nContact {index}")
        print("Name:", contact["name"])
        print("Phone:", contact["phone"])
        print("Email:", contact["email"])


# Function 5: Search contact by name
def search_contact(contacts):
    print("\n--- Search Contact ---")

    search_name = input("Enter name to search: ").strip().lower()

    found = False

    for contact in contacts:
        if search_name in contact["name"].lower():
            print("\nName:", contact["name"])
            print("Phone:", contact["phone"])
            print("Email:", contact["email"])
            found = True

    if not found:
        print("Contact not found.")


# Function 6: Edit a contact
def edit_contact(contacts):
    print("\n--- Edit Contact ---")

    search_name = input("Enter the name to edit: ").strip().lower()

    for contact in contacts:
        if search_name in contact["name"].lower():
            print("Leave a field blank to keep its current value.")

            new_name = input("New name: ").strip()
            new_phone = input("New phone: ").strip()
            new_email = input("New email: ").strip()

            if new_name:
                contact["name"] = new_name

            if new_phone:
                contact["phone"] = new_phone

            if new_email:
                contact["email"] = new_email

            save_contacts(contacts)
            print("Contact updated successfully!")
            return

    print("Contact not found.")


# Function 7: Delete a contact
def delete_contact(contacts):
    print("\n--- Delete Contact ---")

    search_name = input("Enter the name to delete: ").strip().lower()

    for contact in contacts:
        if search_name in contact["name"].lower():
            print("Found:", contact["name"])

            confirm = input("Are you sure you want to delete? (yes/no): ")

            if confirm.lower() == "yes":
                contacts.remove(contact)
                save_contacts(contacts)
                print("Contact deleted successfully!")
            else:
                print("Deletion cancelled.")

            return

    print("Contact not found.")


# Main program
contacts = load_contacts()

while True:
    print("\n===== CONTACT BOOK =====")
    print("1. Add Contact")
    print("2. List Contacts")
    print("3. Search Contact")
    print("4. Edit Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        add_contact(contacts)

    elif choice == "2":
        list_contacts(contacts)

    elif choice == "3":
        search_contact(contacts)

    elif choice == "4":
        edit_contact(contacts)

    elif choice == "5":
        delete_contact(contacts)

    elif choice == "6":
        print("Thank you for using Contact Book!")
        break

    else:
        print("Invalid choice! Please try again.")
