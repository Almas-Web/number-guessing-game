import random

print("Welcome to Number Guessing Game!")
print("Guess a number between 1 and 100")

number = random.randint(1, 100)

guess = 0         
attempts = 0      

while guess != number:
    guess = int(input("Enter your guess: "))
    attempts = attempts + 1

    if guess < 0:
        print("Negative numbers are not allowed! Try again.")
    elif guess < number:
        print("Too Low! Try again.")
    elif guess > number:
        print("Too High! Try again.")
    else:
        print("Congratulations! You guessed it in", attempts, "tries.")
