password = "0"

while password != "python123":
    password = input("Password here: ")
    if password == "python123":
        print("Access granted!")
    else:
        print("Try again!")