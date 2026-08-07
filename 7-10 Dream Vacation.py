responses = {}

polling_active = True
while polling_active:
    name = input("\nEnter your name: ")
    response = input("If you could visit one place in the world, where would you go: ")
    
    responses[name] = response
    
    repeat = input("Would you like another user to respond(yes/no): ")
    if repeat == 'no':
        polling_active = False
        
print("------Poll Results ---------")
for name, response in responses.items():
    print(f"{name} would like to visit {response}")
