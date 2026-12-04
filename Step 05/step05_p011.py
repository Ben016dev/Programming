def bigger(a, b):
    if a - b > 0:
        return a
    elif a - b < 0:
        return b
    else:
        return "neither, they're the same number"

a = float(input("First number: "))
b = float(input("Second number: "))

value = bigger(a, b)

print("The bigger number is " + str(value) + ".")