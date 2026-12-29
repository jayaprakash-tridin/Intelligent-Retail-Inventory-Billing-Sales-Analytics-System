from services import *

# Display Menu
def display_menu():

    print("\n========== RETAIL MANAGEMENT SYSTEM ==========")

    print("1. Add Standard Product")
    print("2. Add Physical Product")
    print("3. Add Digital Product")
    print("4. View Products")
    print("5. Sell Product")
    print("6. View Low Stock Products")
    print("7. View Product Names")
    print("8. View Stock Status")
    print("9. View Total Sales Revenue")
    print("10. View Recent Sales")
    print("11. Compress Sales Records")
    print("0. Exit")

    print("===============================================")


# Main Program
while True:

    display_menu()

    choice = input("Enter your choice: ")

    try:

        if choice == "1":
            id = int(input("Enter Product ID: "))
            name = input("Enter Product Name: ")
            price = float(input("Enter Product Price: "))
            stock = int(input("Enter Stock Quantity: "))
            quantity = int(input("Enter Quantity: "))
            products = load_products()
            add_product(id, name, price, stock)

        elif choice == "2":
            id = int(input("Enter Product ID: "))
            name = input("Enter Product Name: ")
            price = float(input("Enter Product Price: "))
            stock = int(input("Enter Stock Quantity: "))

            add_physical_product(id, name, price, stock)

        elif choice == "3":
            id = int(input("Enter Product ID: "))
            name = input("Enter Product Name: ")
            price = float(input("Enter Product Price: "))
            stock = int(input("Enter Stock Quantity: "))

            add_digital_product(id, name, price, stock)

        elif choice == "4":
            view_products()

        elif choice == "5":
            id = int(input("Enter Product ID: "))
            quantity = int(input("Enter Quantity: "))
            generate_bill(id, quantity)

        elif choice == "6":
            low_stock_alert()

        elif choice == "7":
            products = load_products()
            for product in products:
                print(product.name)

        elif choice == "8":
            view_products()

        elif choice == "9":
            total_sales()

        elif choice == "10":
            recent_sales()

        elif choice == "11":
            print("Compress Sales Records option")

        elif choice == "0":
            print("Thank you!")
            break

        else:
            print("Invalid choice!")

    except ProductNotFoundError as error:
        print(error)

    except InsufficientStockError as error:
        print(error)

    except ValueError:
        print("Please enter valid input!")