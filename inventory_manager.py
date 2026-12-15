from product import Product, CATEGORIES


class InventoryManager:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        for existing in self.products:
            if existing.product_id == product.product_id:
                print(f"Product ID {product.product_id} already exists.")
                return False
        self.products.append(product)
        print(f"Product '{product.name}' added successfully.")
        return True

    def view_all_products(self):
        if len(self.products) == 0:
            print("No products in inventory.")
            return
        print("\n" + "=" * 92)
        print(f"{'ID':<8} {'Name':<22} {'Category':<14} {'Buy($)':>10} {'Sell($)':>10} {'Qty':>8} {'Min':>8}")
        print("-" * 92)
        for product in self.products:
            print(
                f"{product.product_id:<8} "
                f"{product.name:<22} "
                f"{product.category:<14} "
                f"{product.purchase_price:>10.2f} "
                f"{product.selling_price:>10.2f} "
                f"{product.quantity:>8} "
                f"{product.minimum_stock:>8}"
            )
        print("=" * 92)

    def search_product_by_id(self, product_id):
        for product in self.products:
            if product.product_id.lower() == product_id.lower():
                return product
        return None

    def search_product_by_name(self, name_query):
        matches = []
        for product in self.products:
            if name_query.lower() in product.name.lower():
                matches.append(product)
        return matches

    def update_product(self, product_id, name=None, category=None, purchase_price=None, selling_price=None, quantity=None, minimum_stock=None):
        product = self.search_product_by_id(product_id)
        if product is None:
            print(f"Product ID {product_id} not found.")
            return False
        if name is not None and name != "":
            product.name = name
        if category is not None and category in CATEGORIES:
            product.category = category
        if purchase_price is not None:
            product.purchase_price = purchase_price
        if selling_price is not None:
            product.selling_price = selling_price
        if quantity is not None:
            product.quantity = quantity
        if minimum_stock is not None:
            product.minimum_stock = minimum_stock
        print(f"Product {product_id} updated successfully.")
        return True

    def delete_product(self, product_id, confirm="y"):
        product = self.search_product_by_id(product_id)
        if product is None:
            print(f"Product ID {product_id} not found.")
            return False
        if confirm.lower() == "y":
            self.products.remove(product)
            print(f"Product {product_id} deleted successfully.")
            return True
        print("Deletion cancelled.")
        return False
