prompt = "\nEnter your age: "

while True:
    age = int(input(prompt))
    
    if age < 3:
        print("Ticket Price: $0")
    elif age > 3 and age <= 12:
        print("Ticket Price: $10")
    else:
        print("Ticket Price: $15")
