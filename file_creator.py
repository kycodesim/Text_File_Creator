name = input("What's your name? \n")
color = input("Enter your favorite color: \n")
with open('example.txt', 'w') as file:
    file.write(f"{name} created this file")
    file.write(f"\n{name}'s favorite color is {color}")
