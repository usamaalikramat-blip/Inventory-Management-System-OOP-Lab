CATEGORIES = ["Electronics", "Furniture", "Stationery", "Groceries", "Accessories"]


class Product:
    def __init__(self, product_id, name, category, purchase_price, selling_price, quantity, minimum_stock):
        self.product_id = product_id
        self.name = name
        if category in CATEGORIES:
            self.category = category
        else:
            self.category = "Accessories"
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
