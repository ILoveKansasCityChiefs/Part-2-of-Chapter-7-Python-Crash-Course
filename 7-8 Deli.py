sandwich_orders = ['Meatball', 'Chicken', 'Cheese', 'Bologni']
finished_sandwiches = []

while sandwich_orders:
    sandwiches = sandwich_orders.pop()
    print(f"I made your {sandwiches.title()} sandwich")
    
    finished_sandwiches.append(sandwiches)
    
print("\nThe following sandwiches have been made:")
for sandwich in finished_sandwiches:
    print(sandwich)
