# Program 1: Simple Phone Book using a Dictionary and Functions
# Supports adding, searching, updating, deleting, viewing contacts, and exiting.


def add_contact(phone_book):
    """Add a new contact if the name does not already exist."""
    name = input("Enter contact name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return
    key = name.lower()
    if key in phone_book:
        print(f"'{name}' already exists. Use Update to change the number.")
        return
    number = input("Enter phone number: ").strip()
    if not number.isdigit() or len(number) != 10:
        print("Invalid number. Please enter a 10-digit phone number.")
        return
    phone_book[key] = {"name": name, "number": number}
    print(f"Contact '{name}' added successfully.")


def search_contact(phone_book):
    """Search for a contact by name (case-insensitive)."""
    name = input("Enter name to search: ").strip()
    record = phone_book.get(name.lower())
    if record:
        print(f"Found -> {record['name']}: {record['number']}")
    else:
        print(f"Contact '{name}' not found.")


def update_contact(phone_book):
    """Update the phone number of an existing contact."""
    name = input("Enter contact name to update: ").strip()
    key = name.lower()
    if key not in phone_book:
        print(f"Contact '{name}' not found.")
        return
    new_number = input("Enter new 10-digit number: ").strip()
    if not new_number.isdigit() or len(new_number) != 10:
        print("Invalid number. Please enter a 10-digit phone number.")
        return
    phone_book[key]["number"] = new_number
    print(f"Number updated for '{phone_book[key]['name']}'.")


def delete_contact(phone_book):
    """Delete a contact from the phone book."""
    name = input("Enter contact name to delete: ").strip()
    removed = phone_book.pop(name.lower(), None)
    if removed:
        print(f"Contact '{removed['name']}' deleted successfully.")
    else:
        print(f"Contact '{name}' not found.")


def show_contacts(phone_book):
    """Display all saved contacts."""
    if not phone_book:
        print("Phone book is empty.")
        return
    print("\nSaved Contacts:")
    print("-" * 28)
    for record in phone_book.values():
        print(f"{record['name']:<14} : {record['number']}")


def main():
    """Run the menu loop until the user chooses Exit."""
    phone_book = {}

    while True:
        print("\n=== Phone Book Menu ===")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. Update Number")
        print("4. Delete Contact")
        print("5. View All Contacts")
        print("6. Exit")

        choice = input("Enter choice (1-6): ").strip()

        if choice == "1":
            add_contact(phone_book)
        elif choice == "2":
            search_contact(phone_book)
        elif choice == "3":
            update_contact(phone_book)
        elif choice == "4":
            delete_contact(phone_book)
        elif choice == "5":
            show_contacts(phone_book)
        elif choice == "6":
            print("Exiting Phone Book. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
