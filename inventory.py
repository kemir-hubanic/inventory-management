from product import Product, InsufficientStockError


class ProductNotFoundError(Exception):
    pass


class Inventory:
    def __init__(self):
        self._products = {}

    def add_product(self, product):
        if product.sku in self._products:
            raise ValueError(f"Product with SKU {product.sku} already exists")
        self._products[product.sku] = product

    def find_product(self, sku):
        if sku in self._products:
            return self._products[sku]
        else:
            raise ProductNotFoundError(f"Product with SKU {sku} not found")

    def remove_product(self, sku):
        self.find_product(sku)
        del self._products[sku]

    def sell_product(self, sku, amount):
        product = self.find_product(sku)
        product.sell(amount)
        if product.is_low_stock():
            print(f"WARNING: {product.name} (SKU: {product.sku}) "
                  f"there's only {product.quantity}, minimum is {product.min_quantity}!")

    def restock_product(self, sku, amount):
        product = self.find_product(sku)
        product.restock(amount)

    def get_low_stock_products(self):
        return [p for p in self._products.values() if p.is_low_stock()]

    def total_value(self):
        return sum(p.price * p.quantity for p in self._products.values())

    def get_all_products(self):
        return list(self._products.values())