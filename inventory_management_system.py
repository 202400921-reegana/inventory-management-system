items = []

def add_item():
    print("\n----- Add Item -----")
    item = {
        "Item ID": input("Enter Item ID: "),
        "Item Name": input("Enter Item Name: "),
        "Category": input("Enter Category: "),
        "Quantity": input("Enter Quantity: "),
        "Price": input("Enter Price: ")
    }
    items.append(item)
    print("\nItem added successfully!")

def view_items():
    print("\n----- Inventory Items -----")
    if not items:
        print("No items found.")
    else:
        print("-" * 80)
        print(f"{'ID':<10}{'Name':<20}{'Category':<20}{'Quantity':<10}{'Price':<10}")
        print("-" * 80)

        for item in items:
            print(f"{item['Item ID']:<10}{item['Item Name']:<20}{item['Category']:<20}{item['Quantity']:<10}{item['Price']:<10}")

        print("-" * 80)

def search_item():
    iid = input("\nEnter Item ID to Search: ")

    for item in items:
        if item["Item ID"] == iid:
            print("\nItem Found")
            print("-" * 30)
            for key, value in item.items():
                print(f"{key}: {value}")
            return

    print("Item not found.")

def update_item():
    iid = input("\nEnter Item ID to Update: ")

    for item in items:
        if item["Item ID"] == iid:
            print("Enter New Details")
            item["Item Name"] = input("Item Name: ")
            item["Category"] = input("Category: ")
            item["Quantity"] = input("Quantity: ")
            item["Price"] = input("Price: ")
            print("Item updated successfully!")
            return

    print("Item not found.")

def delete_item():
    iid = input("\nEnter Item ID to Delete: ")

    for item in items:
        if item["Item ID"] == iid:
            items.remove(item)
            print("Item deleted successfully!")
            return

    print("Item not found.")

while True:
    print("\n" + "=" * 45)
    print("    INVENTORY MANAGEMENT SYSTEM")
    print("=" * 45)
    print("1. Add Item")
    print("2. View Items")
    print("3. Search Item")
    print("4. Update Item")
    print("5. Delete Item")
    print("6. Exit")
    print("=" * 45)

    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        add_item()
    elif choice == "2":
        view_items()
    elif choice == "3":
        search_item()
    elif choice == "4":
        update_item()
    elif choice == "5":
        delete_item()
    elif choice == "6":
        print("\nThank you for using Inventory Management System.")
        break
    else:
        print("Invalid choice! Please try again.")