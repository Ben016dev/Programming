total = 0
averaage = 0

for number in range(1, 6):
    score = int(input("Test score " + str(number) + ": "))
    total = total + score

average = total / 5

print("Your average is: " + str(f"{average:.2f}"))