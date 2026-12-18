# Inventory Management

A console application in Python for managing the stock of a small shop. It tracks products, handles sales and restocking, and warns you when stock falls below a set minimum.

## Features

- Add products with SKU, name, price, quantity and minimum quantity
- Sell products and update stock automatically
- Restock products
- Low stock warning after every sale
- List all products and show total stock value
- List products with low stock
- Input validation and custom exceptions (`InsufficientStockError`, `ProductNotFoundError`)

## Project structure

```
product.py     # Product class and InsufficientStockError
inventory.py   # Inventory class and ProductNotFoundError
main.py        # Console menu
```

## How to run

Requires Python 3.

```
python main.py
```

## Example

```
--- MENU ---
1. Add product
2. Sell product
3. Restock product
4. Show all products
5. Show low stock products
6. Exit
Choose an option: 1
SKU: M001
Name: Milk
Price: 2.5
Quantity: 10
Minimum quantity: 5
Product Milk added.

Choose an option: 2
SKU: M001
Amount to sell: 6
UPOZORENJE: Milk (SKU: M001) ima samo 4 komada, minimum je 5!
Sale completed.
```

## Screenshots

### Menu
![Menu](screenshots/menu.png)

### Low stock warning
![Low stock warning](screenshots/low-stock-warning.png)

### Error handling
![Error handling](screenshots/error-handling.png)

## What I learned

- Object-oriented programming: classes, encapsulation with `@property`
- Custom exceptions and error handling with `try/except`
- Organizing code into modules