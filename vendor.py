
def add_vendor(vendors):
    print("\n--- Register Vendor ---")

    vendor_id = input("Enter Vendor ID: ")
    name = input("Enter Vendor Name: ")
    category = input("Enter Product Category: ")
    phone = input("Enter Phone Number: ")

    for vendor in vendors:
        if vendor["id"] == vendor_id:
            print("Vendor ID already exists!")
            return

    vendor = {
        "id": vendor_id,
        "name": name,
        "category": category,
        "phone": phone
    }

    vendors.append(vendor)
    print("Vendor registered successfully!")


def view_vendors(vendors):
    print("\n--- Vendor List ---")

    if not vendors:
        print("No vendors registered.")
        return

    for vendor in vendors:
        print("\nVendor ID:", vendor["id"])
        print("Name:", vendor["name"])
        print("Category:", vendor["category"])
        print("Phone:", vendor["phone"])


def search_vendor(vendors):
    vendor_id = input("Enter Vendor ID to search: ")

    for vendor in vendors:
        if vendor["id"] == vendor_id:
            print("\nVendor Found!")
            print("Name:", vendor["name"])
            print("Category:", vendor["category"])
            print("Phone:", vendor["phone"])
            return

    print("Vendor not found.")
