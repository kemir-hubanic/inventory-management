class InsufficientStockError(Exception):
    pass

class Product:
    def __init__(self, sku, name, price, quantity, min_quantity):
        self.sku = sku
        self.name = name
        if price < 0:
            raise ValueError("Price can't be negative")
        self._price = price
        if quantity < 0:
            raise ValueError("Quantity can't be negative")
        self._quantity = quantity
        if min_quantity < 0:
            raise ValueError("Minimum quantity can't be negative")
        self._min_quantity = min_quantity
    
    @property
    def price(self):
        return self._price
    @property
    def quantity(self):
        return self._quantity
    @property 
    def min_quantity(self):
        return self._min_quantity
    
    def sell(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if self._quantity >= amount:
            self._quantity -= amount
        else:
            raise InsufficientStockError(f"Requested {amount}, but only {self._quantity} in stock")
    
    def restock(self, amount):
        if amount > 0:
            self._quantity += amount
        else:
            raise ValueError("Amount must be positive")
    
    def is_low_stock(self):
        return self._quantity < self._min_quantity

    def __str__(self):
        return f"Product: {self.name} ({self.sku}), price: {self._price}, quantity: {self._quantity}"
        