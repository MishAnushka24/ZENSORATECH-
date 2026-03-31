import random

# computer picks a number
secret = random.randint(1, 20)

attempts = 0

# game loop
while True:
    guess = int(input("Guess a number between 1 and 20: "))
    attempts = attempts + 1

    if guess > secret:
        print("Too high, try again!")

    elif guess < secret:
        print("Too low, try again!")

    else:
        print("Congratulations! You found it!")
        print("Total attempts:", attempts)
        break