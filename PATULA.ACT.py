print ("Chaunzey Rei Patula - 8 FREESIA")
def add_product(inventory):
    """Adds a new product to the inventory."""
    name = input("Enter product name: ")
    while True:
        try:
            price = float(input("Enter product price: "))
            if price <= 0:
                print("Price cannot be less than or equal to 0!")
            else:
                break
        except ValueError:
            print("Invalid price. Please enter a number.")

    inventory[name] = price
    print(f"{name} added to inventory with a price of {price}")


def display_products(inventory):
    """Displays all products in the inventory."""
    if not inventory:
        print("No items added first!")
        return

    for i, (name, price) in enumerate(inventory.items(), 1):
        print(f"{i}. {name} - {price}")


def update_price(inventory):
    """Updates the price of an existing product."""
    if not inventory:
        print("No items added first!")
        return

    name = input("Enter item name to update price: ")
    if name not in inventory:
        print("Item not found!")
        return

    while True:
        try:
            new_price = float(input("Enter new price: "))
            if new_price <= 0:
                print("Price cannot be less than or equal to 0!")
            else:
                break
        except ValueError:
            print("Invalid price. Please enter a number.")

    inventory[name] = new_price
    print(f"Price of {name} updated to {new_price}")


def search_product(inventory):
    """Searches for a product by name."""
    if not inventory:
        print("No items added first!")
        return

    name = input("Enter item: ")
    if name in inventory:
        print(f"{name} - {inventory[name]}")
    else:
        print("Product not found!")


def main():
    """Main function to run the inventory system."""
    inventory = {}

    while True:
        print("\n[1] Add product")
        print("[2] Display all products")
        print("[3] Update a price")
        print("[4] Search for a product")
        print("[5] Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            add_product(inventory)
        elif choice == '2':
            display_products(inventory)
        elif choice == '3':
            update_price(inventory)
        elif choice == '4':
            search_product(inventory)
        elif choice == '5':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again")


if __name__ == "__main__":
    main()
