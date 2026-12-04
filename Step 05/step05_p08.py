def print_line(symbol, length):
    print(str(symbol) * int(length))

symbol = input("Enter a symbol (one chracter): ")
length = input("Enter how long the line will be: ")
print_line(symbol, length)