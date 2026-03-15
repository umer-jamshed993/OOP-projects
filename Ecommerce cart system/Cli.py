from src.cart_system import *

catalog = {

    "P1": Product("P1", "Laptop", 100000),

    "P2": Product("P2", "Mouse", 2000),

    "P3": Product("P3", "Keyboard", 5000)

}

strategy = NoDiscount()

cart = ShoppingCart(strategy)


while True:

    print("\n---- E-Commerce Cart ----")

    print("1 Add product")

    print("2 Remove product")

    print("3 Show subtotal")

    print("4 Checkout")

    print("5 Change discount")

    print("6 Exit")

    choice = input("Select option: ")


    try:

        if choice == "1":

            sku = input("Enter SKU: ")

            qty = int(input("Quantity: "))

            cart.add(catalog[sku], qty)

            print("Added successfully")


        elif choice == "2":

            sku = input("Enter SKU: ")

            cart.remove(sku)

            print("Removed")


        elif choice == "3":

            print("Subtotal:", cart.subtotal())


        elif choice == "4":

            for line in cart.receipt_lines():
                print(line)


        elif choice == "5":

            percent = float(input("Enter discount %: "))

            cart.strategy = PercentageDiscount(percent)

            print("Strategy changed")


        elif choice == "6":

            break


    except Exception as e:

        print("Error:", e)