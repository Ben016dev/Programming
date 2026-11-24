rating = 0

while rating < 1 or rating > 10:
    rating = int(input("Rate the movie on a 1-10 scale: "))
    if rating < 1 or rating > 10:
        print("Please enter a rating of 1-10")

print("Your rating: " + str(rating))