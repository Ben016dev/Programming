PASSING_SCORE = 70
numb_students = 0
score = 0
passing = 0
total = 0
chart = ""

while numb_students < 1 or numb_students > 30:
    numb_students = int(input("How many students: "))
    if numb_students < 1 or numb_students > 30:
        print("Please enter a number 1 through 30")

for number in range(1, numb_students +  1):
    score = int(input("Score for student " + str(number) + ": "))
    while score < 0 or score > 100:
        print("Scores must be 0 to 100")
        score = int(input("Score for student " + str(number) + ": "))
    if score > PASSING_SCORE:
        passing += 1
        chart += "*"
    total = total + score

print("-- Class Summary --")
print("Students:  " + str(numb_students))
print("Average:   " + str(f"{total / numb_students:.1f}"))
print("Passing:   " + str(passing))
print("Chart:     " + chart)