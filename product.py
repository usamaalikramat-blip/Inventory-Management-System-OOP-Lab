class Product:
    def __init__(self, product_id, name, category, purchase_price, selling_price, quantity, minimum_stock):
        self.product_id = product_id
        self.name = name
        self.category = category
        self.purchase_price = purchase_price
        self.selling_price = selling_price
        self.quantity = quantity
        self.minimum_stock = minimum_stock

    def display_product(self):
        print("=" * 40)
        print(f"Product ID     : {self.product_id}")
        print(f"Name           : {self.name}")
        print(f"Category       : {self.category}")
        print(f"Purchase Price : ${self.purchase_price:.2f}")
        print(f"Selling Price  : ${self.selling_price:.2f}")
        print(f"Quantity       : {self.quantity}")
        print(f"Minimum Stock  : {self.minimum_stock}")
        print("=" * 40)


product_one = Product("P101", "Wireless Mouse", "Electronics", 12.50, 22.99, 45, 10)
product_two = Product("P102", "Mechanical Keyboard", "Electronics", 35.00, 64.99, 20, 5)
product_three = Product("P103", "Office Chair", "Furniture", 95.00, 159.99, 8, 3)

print("\nSMART INVENTORY MANAGEMENT SYSTEM - PRODUCT CATALOG\n")
product_one.display_product()
product_two.display_product()
product_three.display_product()
