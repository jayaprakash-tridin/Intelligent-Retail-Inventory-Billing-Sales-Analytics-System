import json

from models import Product, PhysicalProduct, DigitalProduct


# Load products
def load_products():

    with open("data/products.json", "r") as file:
        data = json.load(file)

    products = []

    for item in data:

        if item.get("type") == "physical":
            product = PhysicalProduct(
                item["id"],
                item["name"],
                item["price"],
                item["stock"]
            )

        elif item.get("type") == "digital":
            product = DigitalProduct(
                item["id"],
                item["name"],
                item["price"],
                item["stock"]
            )

        else:
            product = Product(
                item["id"],
                item["name"],
                item["price"],
                item["stock"]
            )

        products.append(product)

    return products


# Save products
def save_products(products):

    data = []

    for product in products:

        if isinstance(product, PhysicalProduct):
            product_type = "physical"

        elif isinstance(product, DigitalProduct):
            product_type = "digital"

        else:
            product_type = "general"

        item = {
            "id": product.id,
            "name": product.name,
            "price": product.price,
            "stock": product.stock,
            "type": product_type
        }

        data.append(item)

    with open("data/products.json", "w") as file:
        json.dump(data, file, indent=4)


# Save sales
def save_sales(sale):

    with open("data/sales.jsonl", "a") as file:

        data = {
            "name": sale.name,
            "quantity": sale.quantity,
            "price": sale.price,
            "total": sale.total
        }

        file.write(json.dumps(data) + "\n")


# Load sales
def load_sales():

    sales = []

    with open("data/sales.jsonl", "r") as file:

        for line in file:

            if line.strip():
                sales.append(json.loads(line))

    return sales