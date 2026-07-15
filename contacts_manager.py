# ==========================================================
# Name: Alok Sooryavanshii
# Project: Contact Management System
# Week 3 - Functions & Dictionaries
# ==========================================================

import json
import csv
import re
import os

DATA_FILE = "contacts_data.json"


# ------------------------------
# Load Contacts
# ------------------------------
def load_contacts():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            try:
                return json.load(file)
            except json.JSONDecodeError:
                return {}
    return {}


# ------------------------------
# Save Contacts
# ------------------------------
def save_contacts(contacts):
    with open(DATA_FILE, "w") as file:
        json.dump(contacts, file, indent=4)


# ------------------------------
# Phone Validation
# ------------------------------
def validate_phone(phone):

    phone = re.sub(r"\D", "", phone)

    if len(phone) == 10:
        return True, phone

    return False, None


# ------------------------------
# Email Validation
# ------------------------------
def validate_email(email):

    if email == "":
        return True

    pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'

    return re.match(pattern, email) is not None


# ------------------------------
# Add Contact
# ------------------------------
def add_contact(contacts):

    print("\n===== ADD NEW CONTACT =====")

    while True:

        name = input("Enter Name: ").strip().title()

        if name == "":
            print("Name cannot be empty.")
            continue

        if name in contacts:
            print("Contact already exists.")
            return

        break

    while True:

        phone = input("Enter Phone Number: ").strip()

        valid, clean_phone = validate_phone(phone)

        if valid:
            break

        print("Invalid phone number.")

    while True:

        email = input("Enter Email (Optional): ").strip()

        if validate_email(email):
            break

        print("Invalid Email.")

    address = input("Enter Address (Optional): ").strip()

    group = input(
        "Enter Group (Family/Friends/Work/Other): "
    ).strip().title()

    if group == "":
        group = "Other"

    contacts[name] = {
        "phone": clean_phone,
        "email": email,
        "address": address,
        "group": group
    }

    save_contacts(contacts)

    print("\n✅ Contact Added Successfully!")


# ------------------------------
# Search Contact
# ------------------------------
def search_contact(contacts):

    print("\n===== SEARCH CONTACT =====")

    keyword = input("Enter Name: ").strip().lower()

    found = False

    for name, info in contacts.items():

        if keyword in name.lower():

            found = True

            print("-" * 40)
            print("Name    :", name)
            print("Phone   :", info["phone"])
            print("Email   :", info["email"])
            print("Address :", info["address"])
            print("Group   :", info["group"])

    if not found:
        print("\nNo Contact Found.")


# ------------------------------
# Update Contact
# ------------------------------
def update_contact(contacts):

    print("\n===== UPDATE CONTACT =====")

    name = input("Enter Contact Name: ").strip().title()

    if name not in contacts:
        print("Contact Not Found.")
        return

    print("\nPress Enter to keep old value.\n")

    old = contacts[name]

    phone = input(f"Phone ({old['phone']}): ").strip()

    if phone != "":
        valid, clean_phone = validate_phone(phone)

        if valid:
            old["phone"] = clean_phone
        else:
            print("Invalid Phone Number. Old value kept.")

    email = input(f"Email ({old['email']}): ").strip()

    if email != "":
        if validate_email(email):
            old["email"] = email
        else:
            print("Invalid Email. Old value kept.")

    address = input(f"Address ({old['address']}): ").strip()

    if address != "":
        old["address"] = address

    group = input(f"Group ({old['group']}): ").strip().title()

    if group != "":
        old["group"] = group

    contacts[name] = old

    save_contacts(contacts)

    print("\n✅ Contact Updated Successfully!")


# ------------------------------
# Delete Contact
# ------------------------------
def delete_contact(contacts):

    print("\n===== DELETE CONTACT =====")

    name = input("Enter Contact Name: ").strip().title()

    if name not in contacts:
        print("Contact Not Found.")
        return

    confirm = input(
        f"Delete '{name}' ? (y/n): "
    ).lower()

    if confirm == "y":

        del contacts[name]

        save_contacts(contacts)

        print("✅ Contact Deleted Successfully!")

    else:

        print("Cancelled.")


# ------------------------------
# View All Contacts
# ------------------------------
def view_contacts(contacts):

    print("\n========== ALL CONTACTS ==========")

    if len(contacts) == 0:
        print("No Contacts Available.")
        return

    print("-" * 60)

    count = 1

    for name, info in contacts.items():

        print(f"{count}. {name}")

        print(f"   Phone   : {info['phone']}")

        print(f"   Email   : {info['email']}")

        print(f"   Address : {info['address']}")

        print(f"   Group   : {info['group']}")

        print("-" * 60)

        count += 1


# ------------------------------
# Statistics
# ------------------------------
def statistics(contacts):

    print("\n========== CONTACT STATISTICS ==========")

    total = len(contacts)

    print("Total Contacts :", total)

    groups = {}

    for info in contacts.values():

        group = info["group"]

        groups[group] = groups.get(group, 0) + 1

    print("\nContacts by Group")

    for group, count in groups.items():

        print(f"{group} : {count}")


# ------------------------------
# Export Contacts to CSV
# ------------------------------
def export_csv(contacts):

    if len(contacts) == 0:
        print("\nNo contacts available to export.")
        return

    with open("contacts.csv", "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Name",
            "Phone",
            "Email",
            "Address",
            "Group"
        ])

        for name, info in contacts.items():

            writer.writerow([
                name,
                info["phone"],
                info["email"],
                info["address"],
                info["group"]
            ])

    print("\n✅ Contacts exported to contacts.csv")


# ------------------------------
# Main Menu
# ------------------------------
def menu():

    print("\n" + "=" * 50)
    print("      CONTACT MANAGEMENT SYSTEM")
    print("=" * 50)

    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. View All Contacts")
    print("6. Export to CSV")
    print("7. Statistics")
    print("8. Exit")

    print("=" * 50)


# ------------------------------
# Main Function
# ------------------------------
def main():

    contacts = load_contacts()

    while True:

        menu()

        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":

            add_contact(contacts)

        elif choice == "2":

            search_contact(contacts)

        elif choice == "3":

            update_contact(contacts)

        elif choice == "4":

            delete_contact(contacts)

        elif choice == "5":

            view_contacts(contacts)

        elif choice == "6":

            export_csv(contacts)

        elif choice == "7":

            statistics(contacts)

        elif choice == "8":

            save_contacts(contacts)

            print("\nThank you for using Contact Management System.")

            break

        else:

            print("\nInvalid Choice. Please try again.")


# ------------------------------
# Program Starts Here
# ------------------------------
if __name__ == "__main__":

    main()