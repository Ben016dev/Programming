# Name: Ben Devera
# Date: 12/4/26
# Program: Software Engineering 1

age = int(input("Age: "))

if age >= 65:
    price = 6
elif age < 12:
    price = 5
else:
    price = 10

print("Ticket price: $" + str(price))