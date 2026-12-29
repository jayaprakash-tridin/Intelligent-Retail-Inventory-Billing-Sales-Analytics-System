# Product class
class Product:

    def __init__(self, id, name, price, stock):
        self.id = id
        self.name = name
        self.price = price
        self.stock = stock

# Physical product class
class PhysicalProduct(Product):
    pass

# Degital Product class
class DigitalProduct(Product):
    pass


# Sale class
class Sale:

    def __init__(self, name, quantity, price):
        self.name = name
        self.quantity = quantity
        self.price = price
        self.total = quantity * price