# Courier Parcel Filtering System
# Student: B. Lakshman
# Roll No: 26TEU05R009
# Branch: CSE Core

parcels = [
    [101, "Ravi", "Nellore", "Booked"],
    [102, "Kiran", "Hyderabad", "Delivered"],
    [103, "Lakshmi", "Chennai", "In Transit"],
    [104, "Arun", "Bangalore", "Pending"],
    [105, "Sai", "Nellore", "Delivered"],
    [106, "Rahul", "Chennai", "Booked"],
    [107, "Manoj", "Hyderabad", "Pending"]
]

def display(data):
    print("\nID\tName\tCity\t\tStatus")
    print("-" * 55)
    for p in data:
        print(f"{p[0]}\t{p[1]}\t{p[2]}\t{p[3]}")

def filter_parcels():
    city = input("Enter Destination City: ").strip()
    status = input("Enter Parcel Status: ").strip()

    result = [
        p for p in parcels
        if (not city or p[2].lower() == city.lower())
        and (not status or p[3].lower() == status.lower())
    ]

    if result:
        display(result)
    else:
        print("No Parcels Found!")

while True:
    print("\n--- COURIER PARCEL SYSTEM ---")
    print("1. View All Parcels")
    print("2. Filter Parcels")
    print("3. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        display(parcels)
    elif choice == "2":
        filter_parcels()
    elif choice == "3":
        print("Thank You!")
        break
    else:
        print("Invalid Choice!")