# Creates a dictionary of drinks
drinks = {"drink1": {"item_name": "Coke", "item_code": "A1", "price": 5.00},
          "drink2": {"item_name": "Water", "item_code": "A2", "price": 1.00},
          "drink3": {"item_name": "Apple Juice", "item_code": "A3", "price": 3.00},
          "drink4": {"item_name": "Energy Drink", "item_code": "A4", "price": 5.00},
          }

# Creates a dictionary for snacks
snacks = {"snack1": {"item_name": "Beef Sandwich", "item_code": "B1", "price": 10.00},
          "snack2": {"item_name": "Chips", "item_code": "B2", "price": 5.00},
          "snack3": {"item_name": "Biscuits", "item_code": "B3", "price": 4.50},
          "snack4": {"item_name": "Chocolate Bar", "item_code": "B4", "price": 1.00}
          }

# Puts drinks and snacks into a single variable for convenience
menu = {"drinks": drinks, "snacks": snacks}

# while True loop to keep the entire thing running until the customer presses "n".
while True:
    customer_input = input("Welcome to the vending machine! Would you like to buy anything? (y/n) ").lower().strip() #Starting message, with lower and strip to make sure the vending machine responds appropriately to responses that are similar ("yes", "Y ", "NO", " N ", etc.)
    if customer_input == "y":
        print("Here are the avaliable items:") 
        for category, items in menu.items(): # Shows the menu using a loop so as to be able to be seen constantly.
            print(f"{category.capitalize()}:") # Functions are used to organize the menu properly
            for item_key, item_info in items.items():
                print(f"  {item_info['item_code']}: {item_info['item_name']} - ${item_info['price']:.2f}")

        total = 0.0 # Sets the total amount to 0 for a baseline
        while True: # Another while True loop to keep the option of being able to choose appearing
            item_code = input("Please enter the code for the item you'd like to buy: ").strip()
            found_item = None #Set the customer's basket to empty
            for category, items in menu.items(): # These loops help with the search of the inputted item code
                for key, item_info in items.items():
                    if item_info["item_code"].lower() == item_code.lower():
                        found_item = item_info
                        break
                if found_item:
                    break

            if found_item: # This block of code is for if the item is found, adds to the total, and askes if the customer would like to buy more drinks or snacks
                price = found_item["price"]
                total += price
                print(f"You've selected: {found_item['item_name']} - ${price:.2f}")
                another = input("Would you like to buy another item? (y/n) ").lower().strip() # Makes the vending machine repeatedly ask if the customer would like to buy more items until they type something like "no".
                if another != "y":
                    break
            else: # This is just in case the customer inputs something that's not in the menu.
                print("Item not found. Please try again.")

        print(f"The total amount is: ${total:.2f}") # This block of code is for the checkout.
        while True:
            payment_input = input("Please enter your payment amount: $")
            try:
                payment = float(payment_input) #This is just to make sure the machine is flexibe with whole numbers and decimals
            except ValueError:
                print("Please enter a number for payment.")
                continue

            if payment < total: # This is just to make sure the right amount is paid
                print(f"Insufficient payment. You need at least ${total:.2f}.")
                continue

            change = payment - total #For change calculation
            print(f"${change:.2f} change returned.")
            print("Your items have been dispensed!")
            break

        buy_more = input("Would you like to buy more items? (y/n) ").lower().strip() #Tries to confirm if the customer would like to buy more items.
        if buy_more == "y":
            continue
        else:
            print("Thank you for buying! Have a nice day!") # If the customer types something like "no", the machine displays this message and ends the program.
            break
    else:
        print("Understandable, have a nice day!") # This is for when the customer types something like "n" anyway, the machine displays this message and ends the program.
        break