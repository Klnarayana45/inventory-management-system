class Product:
    def __init__(self, name, price, qty):
        self.name = name
        self.price = price
        self.qty = qty

    def display(self):
        print(f"Name: {self.name} | Price: {self.price} | Quantity: {self.qty}")

    def update_quantity(self, change):
        if self.qty + change < 0:
            print("Not enough stock.")
            return
        self.qty += change
        print(f"Stock updated for {self.name}. New quantity: {self.qty}")


class Inventory:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        for p in self.products:
            if p.name.lower() == product.name.lower():
                print(f"Product {product.name} already exists.")
                return
        self.products.append(product)
        print(f"{product.name} added to inventory.")

    def view_products(self):
        if not self.products:
            print("Inventory is empty.")
        else:
            print("\n----- Inventory List -----")
            for product in self.products:
                product.display()

    def update_stock(self, name, change):
        for product in self.products:
            if product.name.lower() == name.lower():
                product.update_quantity(change)
                return
        print("Product not found.")

    def delete_product(self, name):
        for product in self.products:
            if product.name.lower() == name.lower():
                self.products.remove(product)
                print(f"{name} removed from inventory.")
                return
        print("Product not found.")

    def search_product(self, name):
        for product in self.products:
            if product.name.lower() == name.lower():
                print("Product found:")
                product.display()
                return
        print("Product not found.")

    def total_inventory_value(self):
        total = 0
        for product in self.products:
            total += product.price * product.qty
        print(f"Total inventory value: {total}")


store = Inventory()

while True:
    print("\n------ Inventory Menu ------")
    print("1. Add Product")
    print("2. Update Stock")
    print("3. View Products")
    print("4. Search Product")
    print("5. Delete Product")
    print("6. Total Inventory Value")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter product name: ")
        price = float(input("Enter price: "))
        qty = int(input("Enter quantity: "))
        product = Product(name, price, qty)
        store.add_product(product)

    elif choice == "2":
        name = input("Enter product name: ")
        change = int(input("Enter quantity to add/remove: "))
        store.update_stock(name, change)

    elif choice == "3":
        store.view_products()

    elif choice == "4":
        name = input("Enter product name to search: ")
        store.search_product(name)

    elif choice == "5":
        name = input("Enter product name to delete: ")
        store.delete_product(name)

    elif choice == "6":
        store.total_inventory_value()

    elif choice == "7":
        print("Exiting program.")
        break

    else:
        print("Invalid choice.")