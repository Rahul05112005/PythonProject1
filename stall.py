
def initialize_stalls():
    stalls = [
        {
            "type": "Small",
            "quantity": 10,
            "category": ["Vegetables", "Fruits", "Dairy", "Flowers","others"],
            "fee": 200,
            "available": 10
        },
        {
            "type": "Medium",
            "quantity": 6,
            "category": ["Vegetables", "Fruits", "Dairy", "Flowers","others"],
            "fee": 350,
            "available": 6
        },
        {
            "type": "Large",
            "quantity": 4,
            "category": ["Vegetables", "Fruits", "Dairy", "Flowers","others"],
            "fee": 500,
            "available": 4
        }
    ]

    return stalls


def view_stalls(stalls):
    print("\n--- Stall Details ---")

    for stall in stalls:
        print("\nStall Type:", stall["type"])
        print("Total Quantity:", stall["quantity"])
        print("Price Per Day: Rs.", stall["fee"])
        print("Available:", stall["available"])


def view_available_stalls(stalls):
    print("\n--- Available Stalls ---")

    for stall in stalls:
        if stall["available"] > 0:
            print(
                stall["type"],
                "| Available:", stall["available"],
                "| Price: Rs.", stall["fee"], "/day"
            )
