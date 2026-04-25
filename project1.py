
class Product:
    def __init__(self, product_id, name, price, quantity):
        self._product_id = product_id
        self._name = name
        self._price = price
        self._quantity = quantity

    def get_id(self):
        return self._product_id

    def get_name(self):
        return self._name

    def get_price(self):
        return self._price

    def get_quantity(self):
        return self._quantity

    def set_name(self, name):
        if name.strip() == "":
            print("Invalid name")
            return
        self._name = name

    def set_price(self, price):
        if price < 0:
            print("Invalid price")
            return
        self._price = price

    def set_quantity(self, quantity):
        if quantity < 0:
            print("Invalid quantity")
            return
        self._quantity = quantity

    def display(self):
        print(f"{self._product_id} | {self._name} | {self._price} | {self._quantity}")


# =========================
# Product List (Storage)
# =========================
products = []


# =========================
# Add Product
# =========================
def add_product():
    product_id = input("Enter ID: ").strip()

    for p in products:
        if p.get_id() == product_id:
            print("This ID already exists")
            return

    name = input("Enter Name: ").strip()

    try:
        price = float(input("Enter Price: "))
        quantity = int(input("Enter Quantity: "))
    except ValueError:
        print("Invalid input")
        return

    if name == "" or price < 0 or quantity < 0:
        print("Invalid data")
        return

    products.append(Product(product_id, name, price, quantity))
    print("Product added successfully")


# =========================
# View Products
# =========================
def view_products():
    if len(products) == 0:
        print("No products available")
        return

    print("\nID | Name | Price | Quantity")
    print("-----------------------------")
    for p in products:
        p.display()


# =========================
# Delete Product
# =========================
def delete_product():
    product_id = input("Enter ID to delete: ").strip()

    for p in products:
        if p.get_id() == product_id:
            products.remove(p)
            print("Product deleted successfully")
            return

    print("Product not found")


# =========================
# Update Product
# =========================
def update_product():
    product_id = input("Enter ID to update: ").strip()

    for p in products:
        if p.get_id() == product_id:

            name = input("New Name: ").strip()
            try:
                price = float(input("New Price: "))
                quantity = int(input("New Quantity: "))
            except ValueError:
                print("Invalid input")
                return

            if name != "":
                p.set_name(name)

            p.set_price(price)
            p.set_quantity(quantity)

            print("Product updated successfully")
            return

    print("Product not found")


# =========================
# Menu
# =========================
def menu():
    while True:
        print("\n=== Inventory System ===")
        print("1. Add Product")
        print("2. View Products")
        print("3. Update Product")
        print("4. Delete Product")
        print("5. Exit")

        choice = input("Choose: ")

        if choice == "1":
            add_product()
        elif choice == "2":
            view_products()
        elif choice == "3":
            update_product()
        elif choice == "4":
            delete_product()
        elif choice == "5":
            print("Goodbye")
            break
        else:
            print("Invalid choice")


menu()