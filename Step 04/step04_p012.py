bar = ""
name = input("Player name: ")
score = int(input("Points score: "))

for number in range(1, score + 1):
    bar = bar + "*"

print(name + ": " + bar)