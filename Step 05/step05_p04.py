def avg(a, b, c):
    avg = (a + b + c) / 3
    return avg

a = float(input("Score 1: "))
b = float(input("Score 2: "))
c = float(input("Score 3: "))
print(f"Average:  {avg(a, b, c):.1f}")