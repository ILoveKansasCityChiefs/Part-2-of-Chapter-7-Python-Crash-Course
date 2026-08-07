sandwich_orders = ['Meatball','Pastrami', 'Chicken','Pastrami' ,'Cheese','Pastrami', 'Bologni']
print("The deli has run out of pastrami")
while 'Pastrami' in sandwich_orders:
    sandwich_orders.remove('Pastrami')
finished_sandwiches = []

while sandwich_orders:
    sandwiches = sandwich_orders.pop()
    print(f"I made your {sandwiches.title()} sandwich")
    
    finished_sandwiches.append(sandwiches)
    
print("\nThe following sandwiches have been made:")
for sandwich in finished_sandwiches:
    print(sandwich)
