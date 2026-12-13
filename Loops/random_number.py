"""Number guessing game"""

import random 
num = random.randint(1,50)

tries = 5

while True:
    guess = int(input("please guess your number between 1 and 50:")) 
    if num == guess:
        tries += 1
        print(f"you guess the number in {tries} tries.")
        break

    elif num < guess:
        print("go to a little lower")
        tries += 1

    elif num > guess:
        print("go to a little higher")
        tries += 1

    else: 
       tries += 1
       print("sorry you are wrong")


#  Example in 5 tries guess your number 
import random

num = random.randint(1, 50)
tries = 5

while tries > 0:
    guess = int(input("Guess a number between 1 and 50: "))

    if num == guess:
        print(f"Correct! You guessed it in {6 - tries} tries.")
        break

    elif num < guess:
        print("Go a little lower.")

    else:
        print("Go a little higher.")

    tries -= 1

else:
    print(f"Game over! The correct number was {num}.")