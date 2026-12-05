def print_receipt(bookings):
    print("\n========== BOOKING FEE RECEIPT ==========")

    if not bookings:
        print("No bookings available!")
        return

    vendor_id = input("Enter Vendor ID: ")

    for booking in bookings:
        if booking["vendor_id"] == vendor_id:

            print("\nVendor Name:", booking["vendor_name"])
            print("Vendor ID:", booking["vendor_id"])
            print("Stall Type:", booking["stall_type"])
            print("Booking Days:", booking["days"])

            print("-----------------------------------------")
            print("Fee Per Day: Rs.", booking["fee_per_day"])
            print("Total Amount: ₹", booking["total_fee"])
            print("-----------------------------------------")

            print("       Thank You For Booking!")
            print("=========================================")
            return

    print("Booking not found!")