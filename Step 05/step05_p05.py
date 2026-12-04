def is_even(number):
    return number % 2 == 0

number = int(input("Enter a whole number: "))

if is_even(number):
    print(str(number) + " is even.")
else:
    print(str(number) + " is odd.")