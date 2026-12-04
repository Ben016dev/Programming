def to_fahrenheit(celsius):
    fahrenheit = celsius * 9 / 5 + 32
    return fahrenheit

print("Celsius  Fahreneheit")
for celsius in range(0, 101, 20):
    farenehit = to_fahrenheit(celsius)
    print(f"{celsius:<9}{farenehit}")