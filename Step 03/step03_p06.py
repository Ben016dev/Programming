# Name: Benjamin Devera
# Date: 11/23/26

rating = float(input("Rating (1-5):" ))
if rating % 1 == 0:
    rating = int(rating)

if rating <= 5 and rating >= 1:
    if rating >= 3:
        print("Thanks for your rating of " + str(rating))
    else:
        print("Thanks for your rating")
else:
    print("Error: Rating must be 1 to 5")
