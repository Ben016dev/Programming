# Name: Benjamin Devera
# Date: 11/23/26

SECRET = "python"

guess = input("Guess the word: ")

if guess.lower() == SECRET:
    print("Correct!")
else:
    print("Wrong guess.")
