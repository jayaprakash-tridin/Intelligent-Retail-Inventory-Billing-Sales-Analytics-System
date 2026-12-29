from models import Product, Sale, PhysicalProduct, DigitalProduct

from storage import load_products, save_products
from storage import save_sales, load_sales

from exceptions import ProductNotFoundError
from exceptions import InsufficientStockError


# Add product
def add_product(id, name, price, stock):

    products = load_products()

    product = Product(id, name, price, stock)

    products.append(product)

    save_products(products)

    print("Product added successfully!")
    
# add physical product
def add_physical_product(id, name, price, stock):

    products = load_products()

    product = PhysicalProduct(id, name, price, stock)

    products.append(product)

    save_products(products)

    print("Physical Product added successfully!")
    
# Add Digital Product
def add_digital_product(id, name, price, stock):

    products = load_products()

    product = DigitalProduct(id, name, price, stock)

    products.append(product)

    save_products(products)

    print("Digital Product added successfully!")


# View products
def view_products():

    products = load_products()

    print("\n----- PRODUCT LIST -----")

    for product in products:

        print("ID:", product.id)
        print("Name:", product.name)
        print("Price:", product.price)
        print("Stock:", product.stock)
        print("-------------------")


# Search product
def search_product(id):

    products = load_products()

    for product in products:

        if product.id == id:
            return product

    raise ProductNotFoundError("Product not found!")


# Update stock
def update_stock(id, quantity):

    products = load_products()

    for product in products:

        if product.id == id:

            product.stock = quantity

            save_products(products)

            print("Stock updated successfully!")
            return

    raise ProductNotFoundError("Product not found!")


# Delete product
def delete_product(id):

    products = load_products()

    for product in products:

        if product.id == id:

            products.remove(product)

            save_products(products)

            print("Product deleted successfully!")
            return

    raise ProductNotFoundError("Product not found!")


# Generate bill
def generate_bill(id, quantity):

    products = load_products()

    for product in products:

        if product.id == id:

            if quantity <= 0:
                print("Invalid quantity!")
                return

            if product.stock < quantity:
                raise InsufficientStockError("Not enough stock!")

            sale = Sale(
                product.name,
                quantity,
                product.price
            )

            product.stock -= quantity

            save_products(products)

            save_sales(sale)

            print("\n----- CUSTOMER BILL -----")
            print("Product:", sale.name)
            print("Quantity:", sale.quantity)
            print("Price:", sale.price)
            print("Total Amount:", sale.total)
            print("-------------------------")

            return

    raise ProductNotFoundError("Product not found!")


# View sales
def view_sales():

    sales = load_sales()

    print("\n----- SALES RECORDS -----")

    for sale in sales:

        print(sale)


# Low stock alert
def low_stock_alert():

    products = load_products()

    print("\n----- LOW STOCK PRODUCTS -----")

    for product in products:

        if product.stock <= 10:

            print(product.name, "-", product.stock)


# Total sales revenue
def total_sales():

    sales = load_sales()

    total = 0

    for sale in sales:

        total += sale["total"]

    print("Total Sales Revenue:", total)


# Recent sales
def recent_sales():

    sales = load_sales()

    print("\n----- RECENT SALES -----")

    for sale in sales[-5:][::-1]:

        print(sale)