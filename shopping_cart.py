class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class ShoppingCart:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)
        print(product.name, "added to cart")

    def remove_product(self, product):
        if product in self.products:
            self.products.remove(product)
            print(product.name, "removed from cart")

    def total_price(self):
        return sum(product.price for product in self.products)

    def __len__(self):
        return len(self.products)

    def __str__(self):
        details = "Shopping Cart:\n"

        for product in self.products:
            details += f"{product.name} - {product.price}\n"

        return details


p1 = Product("Laptop", 50000)
p2 = Product("Mouse", 1000)

cart = ShoppingCart()

cart.add_product(p1)
cart.add_product(p2)

print(cart)
print("Number of products:", len(cart))
print("Total price:", cart.total_price())
