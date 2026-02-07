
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

coins = {
    "quarters": 0.25,
    "dimes": 0.10,
    "nickels": 0.05,
    "pennies": 0.01
}

profit = 0


def resource_check():
    stuff= MENU[user]["ingredients"]
    for item in stuff:
        if stuff[item] > resources.get(item,0):
            print(f"Sorry {item} is insufficient to make your drink ")
            return False
    return True
def take_coins():
    total_user = 0
    print(f"{user} costs $ {MENU[user]['cost']}")
    for item,value in coins.items():
        number= int(input(f"enter the number of {item} you wanna insert\n"))
        total_user+=number*value
    return total_user


while True:
    user = input("what would you like to have? (espresso/latte/cappuccino)\n").lower()
    if user not in ["espresso", "latte", "cappuccino", "off", "report"]:
        print("Invalid choice. Please try again.")
        continue
    if user== "off":
        print("Thanks for using the machine!")
        break
    elif user=="report":
        for key, value in resources.items():
            if key=="coffee":
                print(f"{key} : {value}g")
            else:
                print(f"{key} : {value}ml")
        print(f"money: ${profit}")
        continue

    if resource_check():
        user_payment=take_coins()
        if user_payment < MENU[user]['cost']:
            balance=round(abs(user_payment-MENU[user]['cost']),2)
            print(f"Sorry that's not enough money. ${user_payment} refunded. You were short by $ {balance}. Try again!")
        else:
            profit+=MENU[user]["cost"]
            for item ,value in MENU[user]["ingredients"].items():
                resources[item]-=value

            print(f" You entered a total of $ {user_payment}.Here is your balance $ {round(user_payment -MENU[user]['cost'],2)}. Enjoy your {user} and have a great day ahead! ")
    else:
        continue











