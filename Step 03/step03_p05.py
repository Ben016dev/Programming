# Name: Benjamin Devera
# Date: 11/23/26

age = int(input("Enter your age: "))

if age >= 16:
    permit = input("Do you have a permit? (y/n): ")
    if permit.lower() == "y":
        print("You can drive with someone who has a valid driving lisence")
    elif permit.lower() == "n":
        print("Not until you get a permit")
    else:
        print("Please try again, you put in a wrong character for permit status")
else:
    print("You're too young to drive")
