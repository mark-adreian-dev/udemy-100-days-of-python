from art import logo
from machine_data import MENU, resources, coins_amount

coffee_machine_on = True
coffee_machine_revenue = 0

def display_menu():
    print(logo)
    print("*" * 10 + " " * 2 + "Menu " + "*" * 10)
    for coffee, coffee_value in MENU.items():
        print(f"{coffee.title()}: ${coffee_value["cost"]}")
    print("*" * 10 + " " * 2 + "Menu " + "*" * 10)
    print("\n" * 1)

def show_report():
    print("📋 Coffee Machine Reports")
    for resource, resource_value in resources.items():
        if resource == "water" or resource == "milk":
            print(f"{resource.title()}: {resource_value}ml")
        elif resource == "coffee":
            print(f"{resource.title()}: {resource_value}g")

    print(f"Money: ${coffee_machine_revenue}")

def get_order():
    display_menu()
    order = input("What would you like? (espresso/latte/cappuccino): ")
    if order == "off":
        return "off"
    elif order == "report":
        return "report"
    elif order not in MENU.keys():
        print("Sorry, that's not a valid option. Please try again.")
        return get_order()

    return order

def check_resources(order, ingredients):
    global resources
    if resources["water"] < ingredients["water"]:
        print("Sorry, there is not enough water.")
        return False

    if order != "espresso":
        if resources["milk"] < ingredients["milk"] and order != "espresso":
            print("Sorry, there is not enough milk.")
            return False

    if resources["coffee"] < ingredients["coffee"]:
        print("Sorry, there is not enough coffee.")
        return False

    return True

def turn_off_coffee_machine():
    global coffee_machine_on
    print("Coffee machine turned off. ⏻")
    coffee_machine_on = False

def get_quarters():
    try:
        quarters = int(input("How many quarters?: "))
        return quarters
    except ValueError:
        print("Invalid input. Please try again.")
        return get_quarters()

def get_dimes():
    try:
        dimes = int(input("How many dimes?: "))
        return dimes
    except ValueError:
        print("Invalid input. Please try again.")
        return get_dimes()

def get_nickles():
    try:
        nickles = int(input("How many nickles?: "))
        return nickles
    except ValueError:
        print("Invalid input. Please try again.")
        return get_nickles()

def get_pennies():
    try:
        pennies = int(input("How many pennies?: "))
        return pennies
    except ValueError:
        print("Invalid input. Please try again.")
        return get_pennies()

def get_total_payment():
    global coffee_machine_revenue
    coin_quarters = get_quarters()
    coin_dimes = get_dimes()
    coin_nickles = get_nickles()
    coin_pennies = get_pennies()

    total_quarters = coin_quarters * coins_amount["quarters"]
    total_dimes = coin_dimes * coins_amount["dimes"]
    total_nickles = coin_nickles * coins_amount["nickles"]
    total_pennies = coin_pennies * coins_amount["pennies"]

    total_payment = total_quarters + total_dimes + total_nickles + total_pennies
    return total_payment

def process_payment(cost):
    global coffee_machine_revenue
    total_payment = get_total_payment()

    if total_payment > cost:
        coffee_machine_revenue += cost
        change = total_payment - cost
        print("Your change is: $" + str(round(change, 2)) + ".")
        return True

    elif total_payment < cost:
        print(f"Sorry, that's not enough money. ${total_payment} refunded.")
        return False

    else:
        return True

def create_coffee(order, ingredients):
    global resources

    resources["coffee"] -= ingredients["coffee"]
    resources["water"] -= ingredients["water"]
    if order != "espresso":
        resources["milk"] -= ingredients["milk"]

    print(f"Here is your {order} ☕! Thank you for your time.")

while coffee_machine_on:
    request =  get_order()

    if request == "off":
        turn_off_coffee_machine()
    elif request == "report":
        show_report()
    else:
        order_ingredients = MENU[request]["ingredients"]
        order_cost = MENU[request]["cost"]
        if check_resources(request, order_ingredients):
            if process_payment(order_cost):
                create_coffee(request, order_ingredients)
