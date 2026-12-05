from vendor import add_vendor, view_vendors, search_vendor
from stall import initialize_stalls, view_stalls, view_available_stalls
from booking import book_stall, view_bookings
from fees import  print_receipt


# Shared data structures
vendors = []
stalls = initialize_stalls()
bookings = []


def main():

    while True:

        print("\n======================================")
        print("   FARMERS' MARKET STALL PLANNER")
        print("======================================")

        print("1. Register Vendor")
        print("2. View Vendors")
        print("3. Search Vendor")
        print("4. View Stall Details")
        print("5. View Available Stalls")
        print("6. Book / Allocate Stall")
        print("7. View Bookings")
        print("8. Print Reciept")
        print("9. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_vendor(vendors)

        elif choice == "2":
            view_vendors(vendors)

        elif choice == "3":
            search_vendor(vendors)

        elif choice == "4":
            view_stalls(stalls)

        elif choice == "5":
            view_available_stalls(stalls)

        elif choice == "6":
            book_stall(vendors, stalls, bookings)

        elif choice == "7":
            view_bookings(bookings)

        elif choice == "8":
            print_receipt(bookings)

        elif choice == "9":
            print("Thank you for using Farmers' Market Stall Planner!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()