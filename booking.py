
def book_stall(vendors, stalls, bookings):
    print("\n--- Book a Stall ---")

    vendor_id = input("Enter Vendor ID: ")

    selected_vendor = None

    for vendor in vendors:
        if vendor["id"] == vendor_id:
            selected_vendor = vendor
            break

    if selected_vendor is None:
        print("Vendor not found!")
        return

    print("\nSelect Stall Type:")
    print("1. Small  - Rs. 200/day")
    print("2. Medium - Rs. 350/day")
    print("3. Large  - Rs. 500/day")

    choice = input("Enter your choice: ")

    if choice == "1":
        stall_type = "Small"
    elif choice == "2":
        stall_type = "Medium"
    elif choice == "3":
        stall_type = "Large"
    else:
        print("Invalid choice!")
        return

    selected_stall = None

    for stall in stalls:
        if stall["type"] == stall_type:
            selected_stall = stall
            break

    if selected_stall["available"] == 0:
        print("Sorry! No", stall_type, "stalls available.")
        return


    days = int(input("Enter number of booking days: "))

    if days <= 0:
        print("Invalid number of days!")
        return

    total_fee = selected_stall["fee"] * days

    booking = {
        "vendor_id": vendor_id,
        "vendor_name": selected_vendor["name"],
        "stall_type": stall_type,
        "days": days,
        "fee_per_day": selected_stall["fee"],
        "total_fee": total_fee
    }

    bookings.append(booking)

    selected_stall["available"] -= 1

    print("\nStall booked successfully!")
    print("VendorID:", selected_vendor["id"])
    print("Vendor:", selected_vendor["name"])
    print("Stall Type:", stall_type)
    print("Booking Days:", days)
    print("Total Fee: Rs.", total_fee)


def view_bookings(bookings):
    print("\n--- Booking Records ---")

    if not bookings:
        print("No bookings found.")
        return

    for booking in bookings:
        print("\nVendor:", booking["vendor_name"])
        print("Stall Type:", booking["stall_type"])
        print("Booking Days:", booking["days"])
        print("Total Fee: Rs.", booking["total_fee"])
