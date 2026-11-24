# Name: Benjamin Devera
# Date: 11/23/26

number = int(input("Enter a whole number: "))

number_small = number % 2

if number_small == 0:
    print(str(number) + " is even.")
else:
    print(str(number) + " is odd.")
