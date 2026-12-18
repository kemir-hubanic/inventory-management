from product import Product, InsufficientStockError
from inventory import Inventory, ProductNotFoundError


def add_product_menu(inventory):
    try:
        sku = input("SKU: ")
        name = input("Name: ")
        price = float(input("Price: "))
        quantity = int(input("Quantity: "))
        min_quantity = int(input("Minimum quantity: "))
        product = Product(sku, name, price, quantity, min_quantity)
        inventory.add_product(product)
        print(f"Product {name} added.")
    except ValueError as e:
        print(f"Error: {e}")


def sell_product_menu(inventory):
    try:
        sku = input("SKU: ")
        amount = int(input("Amount to sell: "))
        inventory.sell_product(sku, amount)
        print("Sale completed.")
    except ValueError as e:
        print(f"Error: {e}")
    except ProductNotFoundError as e:
        print(f"Error: {e}")
    except InsufficientStockError as e:
        print(f"Error: {e}")


def restock_product_menu(inventory):
    try:
        sku = input("SKU: ")
        amount = int(input("Amount to add: "))
        inventory.restock_product(sku, amount)
        print("Stock updated.")
    except ValueError as e:
        print(f"Error: {e}")
    except ProductNotFoundError as e:
        print(f"Error: {e}")


def show_all_products(inventory):
    products = inventory.get_all_products()
    if not products:
        print("No products.")
        return
    for product in products:
        print(product)
    print(f"Total stock value: {inventory.total_value():.2f}")


def show_low_stock_products(inventory):
    products = inventory.get_low_stock_products()
    if not products:
        print("No products with low stock.")
        return
    for product in products:
        print(product)


def main():
    inventory = Inventory()

    while True:
        print("\n--- MENU ---")
        print("1. Add product")
        print("2. Sell product")
        print("3. Restock product")
        print("4. Show all products")
        print("5. Show low stock products")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_product_menu(inventory)
        elif choice == "2":
            sell_product_menu(inventory)
        elif choice == "3":
            restock_product_menu(inventory)
        elif choice == "4":
            show_all_products(inventory)
        elif choice == "5":
            show_low_stock_products(inventory)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid option, choose 1-6.")


if __name__ == "__main__":
    main()