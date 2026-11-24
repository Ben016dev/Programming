number = 1

while number != 0:
    number = int(input("Enter a number: "))
    if number > 0:
        print("Positive")
    elif number < 0:
        print("Negative")

print("All done.")