import contacts_manager

contacts = {
    "Alok": {
        "phone": "9876543210",
        "email": "alok@example.com",
        "address": "Patna",
        "group": "Friends"
    },
    "Rahul": {
        "phone": "9123456780",
        "email": "rahul@example.com",
        "address": "Delhi",
        "group": "Work"
    }
}

print("========== TEST CONTACTS ==========")

contacts_manager.view_contacts(contacts)

print("\nStatistics")
contacts_manager.statistics(contacts)

print("\nCSV Export Test")
contacts_manager.export_csv(contacts)

print("\nAll Tests Completed Successfully!")