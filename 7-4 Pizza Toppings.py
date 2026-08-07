pizza_topping = "\nEnter a pizza topping to add onto your pizza"
pizza_topping += "\nEnter 'quit' to end program "

while True:
    topping = input(pizza_topping)
    
    if topping == 'quit':
        break
    else:
        print(f"Adding {topping} onto your pizza")
