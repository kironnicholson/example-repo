from pickle import GLOBAL

MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

money = 0


#Function that collects the user's input
def machine_interface():
    drink = input("What would you like? (espresso/latte/cappuccino): ").lower()
    if drink == "off":
        print("Machine turning off.")
    elif drink == "report":
        print_report()
        go_again()
    elif drink == "espresso":
        if check_resources("espresso") == True:
            if check_transaction_successful("espresso") == True:
                make_coffee("espresso")
                go_again()
        else:
            print("Not enough resources, please check machine")
    elif drink == "latte":
        if check_resources("latte") == True:
            if check_transaction_successful("latte") == True:
                make_coffee("latte")
                go_again()
        else:
            print("Not enough resources, please check machine")
    elif drink == "cappuccino":
        if check_resources("cappuccino") == True:
            if check_transaction_successful("cappuccino") == True:
                make_coffee("cappuccino")
                go_again()
        else:
            print("Not enough resources, please check machine")
    else:
        print("Unknown input, please try again.")
        machine_interface()
        go_again()

#Function that prints report
def print_report():
    for resource, value in resources.items():
        print(f"{resource}: {value}")
    print(f"Money: {money}")

#Function that checks if there are enough resources to make the hot beverage
def check_resources(coffee_type):
    if coffee_type == "espresso":
        if resources["water"] >= MENU["espresso"]["ingredients"]["water"] and resources["coffee"] >= MENU["espresso"]["ingredients"]["coffee"]:
            return True
        else:
            return False
            print("Sorry, please check machine resources.")
    elif coffee_type == "latte":
        if resources["water"] >= MENU["latte"]["ingredients"]["water"] and resources["coffee"] >= \
                MENU["latte"]["ingredients"]["coffee"] and resources["milk"] >= MENU["latte"]["ingredients"]["milk"]:
            return True
        else:
            return False
            print("Sorry, please check machine resources.")
    elif coffee_type == "cappuccino":
        if resources["water"] >= MENU["cappuccino"]["ingredients"]["water"] and resources["coffee"] >= \
                MENU["cappuccino"]["ingredients"]["coffee"] and resources["milk"] >= MENU["cappuccino"]["ingredients"]["milk"]:
            return True
        else:
            return False
        print("Sorry, please check machine resources.")

def process_coins():
    print("Let's pay for our coffee!")

    quarters = int(input("How many quarters? ")) * 0.25
    dimes = int(input("How many dimes? ")) * 0.10
    nickels = int(input("How many nickels? ")) * 0.05
    pennies = int(input("How many pennies? ")) * 0.01

    return quarters + dimes + nickels + pennies

def check_transaction_successful(drink):
    global money
    money_inserted = process_coins()
    if drink == "espresso" and money_inserted > MENU[drink]["cost"]:
        refund = money_inserted - MENU[drink]["cost"]
        print(f"You inserted more money than was needed, your refund is ${round(refund, 2)}."
              f"\n Making your hot beverage now!")
        money += MENU[drink]["cost"]
        return True
    elif drink == "espresso" and money_inserted == MENU[drink]["cost"]:
        print("You inserted the correct amount of money, making your hot beverage now!")
        money += MENU[drink]["cost"]
        return True
    elif drink == "latte" and money_inserted > MENU[drink]["cost"]:
        refund = money_inserted - MENU[drink]["cost"]
        print(f"You inserted more money than was needed, your refund is ${round(refund, 2)}."
              f"\n Making your hot beverage now!")
        money += MENU[drink]["cost"]
        return True
    elif drink == "latte" and money_inserted == MENU[drink]["cost"]:
        print("You inserted the correct amount of money, making your hot beverage now!")
        money += MENU[drink]["cost"]
        return True
    elif drink == "cappuccino" and money_inserted > MENU[drink]["cost"]:
        refund = money_inserted - MENU[drink]["cost"]
        print(f"You inserted more money than was needed, your refund is ${round(refund, 2)}."
              f"\n Making your hot beverage now!")
        money += MENU[drink]["cost"]
        return True
    elif drink == "cappuccino" and money_inserted == MENU[drink]["cost"]:
        print("You inserted the correct amount of money, making your hot beverage now!")
        money += MENU[drink]["cost"]
        return True
    else:
        print("Sorry, that's not enough money. Money refunded.")
        return False

def make_coffee(drink):
    if drink == "espresso":
        resources["water"] -= MENU[drink]["ingredients"]["water"]
        resources["coffee"] -= MENU[drink]["ingredients"]["coffee"]
        print("Here is your espresso, enjoy!")
    elif drink == "latte":
        resources["water"] -= MENU[drink]["ingredients"]["water"]
        resources["coffee"] -= MENU[drink]["ingredients"]["coffee"]
        resources["milk"] -= MENU[drink]["ingredients"]["milk"]
        print("Here is your latte, enjoy!")
    elif drink == "cappuccino":
        resources["water"] -= MENU[drink]["ingredients"]["water"]
        resources["coffee"] -= MENU[drink]["ingredients"]["coffee"]
        resources["milk"] -= MENU[drink]["ingredients"]["milk"]
        print("Here is your cappuccino, enjoy!")

def go_again():
    user_input = input("Would you like to go again? (Type 'yes' or 'no') ").lower()
    if user_input == "yes":
        machine_interface()
    if user_input == "no":
        print("Thank you!")
    else:
        print("Unknown input.")
        go_again()

machine_interface()













