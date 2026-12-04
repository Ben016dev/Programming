def grade(score):
    if score >= 90:
        letter_grade = "A"
        return letter_grade
    elif score >= 80:
        letter_grade = "B"
        return letter_grade
    elif score >= 70:
         letter_grade = "C"
         return letter_grade
    elif score >= 60:
        letter_grade = "D"
        return letter_grade
    else:
        letter_grade = "F"
        return letter_grade

score = int(input("Score: "))
grade(score)
letter_grade = grade(score)
print("Letter grade: " + str(letter_grade))