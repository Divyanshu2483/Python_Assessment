# Q9. Develop a dictionary-based inventory management system where users can add products, update quantity, search products, and display low-stock items.
class Inventory:
    def __init__(self):
        self.products = {}

    def add_product(self, name, quantity):
        if name in self.products:
            self.products[name] += quantity
        else:
            self.products[name] = quantity

    def update_quantity(self, name, quantity):
        if name in self.products:
            self.products[name] = quantity
        else:
            print("Product not found.")

    def search_product(self, name):
        return self.products.get(name, "Product not found.")

    def display_low_stock(self, threshold):
        low_stock_items = {name: qty for name, qty in self.products.items() if qty < threshold}
        return low_stock_items      
# Main program
inventory = Inventory()
while True:
    print("\nMenu:")
    print("1. Add Product")
    print("2. Update Quantity")
    print("3. Search Product")
    print("4. Display Low-Stock Items")
    print("5. Exit")
    choice = input("Enter your choice (1-5): ")

    if choice == '1':
        name = input("Enter product name: ")
        quantity = int(input("Enter quantity: "))
        inventory.add_product(name, quantity)
        print(f"Added {quantity} of {name}.")
    elif choice == '2':
        name = input("Enter product name: ")
        quantity = int(input("Enter new quantity: "))
        inventory.update_quantity(name, quantity)
        print(f"Updated {name} to {quantity}.")
    elif choice == '3':
        name = input("Enter product name to search: ")
        result = inventory.search_product(name)
        print(result)
    elif choice == '4':
        threshold = int(input("Enter low stock threshold: "))
        low_stock_items = inventory.display_low_stock(threshold)
        if low_stock_items:
            print("Low-stock items:")
            for name, qty in low_stock_items.items():
                print(f"{name}: {qty}")
        else:
            print("No low-stock items.")
    elif choice == '5':
        print("Exiting the application. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")
#--------------------- output:---------------------
# Menu:
# 1. Add Product
# 2. Update Quantity
# 3. Search Product
# 4. Display Low-Stock Items
# 5. Exit
# Enter your choice (1-5): 4
# Enter low stock threshold: 2
# No low-stock items.   
