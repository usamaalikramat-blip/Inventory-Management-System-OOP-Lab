from product import Product, CATEGORIES
from inventory_manager import InventoryManager


def load_sample_products(manager):
    manager.add_product(Product("P101", "Wireless Mouse", "Electronics", 12.50, 22.99, 45, 10))
    manager.add_product(Product("P102", "Mechanical Keyboard", "Electronics", 35.00, 64.99, 20, 5))
    manager.add_product(Product("P103", "Office Chair", "Furniture", 95.00, 159.99, 8, 3))


def run_menu():
    manager = InventoryManager()
    load_sample_products(manager)

    while True:
        print("\n--- ANNAS CODE: PRODUCT & INVENTORY MENU ---")
        print("1. View All Products")
        print("2. Add Product")
        print("3. Search Product by ID")
        print("4. Search Product by Name")
        print("5. Update Product")
        print("6. Delete Product")
        print("7. Exit")

        choice = input("Enter choice (1-7): ").strip()

        if choice == "1":
            manager.view_all_products()
        elif choice == "2":
            pid = input("Product ID: ").strip()
            name = input("Name: ").strip()
            print("Categories:", ", ".join(CATEGORIES))
            cat = input("Category: ").strip()
            buy = float(input("Purchase Price: "))
            sell = float(input("Selling Price: "))
            qty = int(input("Quantity: "))
            min_stock = int(input("Minimum Stock: "))
            manager.add_product(Product(pid, name, cat, buy, sell, qty, min_stock))
        elif choice == "3":
            pid = input("Enter Product ID: ").strip()
            found = manager.search_product_by_id(pid)
            if found is not None:
                found.display_product()
            else:
                print("Product not found.")
        elif choice == "4":
            query = input("Enter Product Name: ").strip()
            results = manager.search_product_by_name(query)
            if len(results) == 0:
                print("No matching products found.")
            else:
                for item in results:
                    item.display_product()
        elif choice == "5":
            pid = input("Enter Product ID to update: ").strip()
            name = input("New Name (leave blank to keep): ").strip()
            cat = input("New Category (leave blank to keep): ").strip()
            qty_str = input("New Quantity (leave blank to keep): ").strip()
            qty = int(qty_str) if qty_str != "" else None
            manager.update_product(
                pid,
                name=name if name != "" else None,
                category=cat if cat != "" else None,
                quantity=qty,
            )
        elif choice == "6":
            pid = input("Enter Product ID to delete: ").strip()
            confirm = input("Confirm delete? (y/n): ").strip()
            manager.delete_product(pid, confirm)
        elif choice == "7":
            print("Exiting Product & Inventory Module.")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    run_menu()
