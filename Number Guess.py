import random

secret_number = random.randint(1, 50)
print("I'm going to pick a number from 1 to 50. Guess it!")

attempts = 0

while attempts < 5:
    guess = int(input("Pick a number from 1 to 50: "))
    attempts += 1

    if guess == secret_number:
        print("You guessed it! The number was", secret_number)
        break
    elif guess < secret_number:
        print("Too low!")
    else:
        print("Too high!")

    if attempts == 3:
        print("Hint 1: The number is between", max(1, secret_number - 5), "and", min(50, secret_number + 5))
    elif attempts == 4:
        if secret_number % 2 == 0:
            print("Hint 2: The number is even!")
        else:
            print("Hint 2: The number is odd!")
    else:
        if attempts < 3:
            print("Keep guessing! Hints unlock on attempt 3.")

if attempts >= 5 and guess != secret_number:
    print("Out of tries! The secret number was", secret_number)
