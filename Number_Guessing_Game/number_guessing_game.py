import random as ra


def guess_number():
    number = ra.randint(1, 100)
    guess = 0
    while guess != number:
        try:
            guess = int(input("Enter a number between 1 and 100: "))
            if guess < number:
                print("Too low")
            elif guess > number:
                print("Too high")
        except ValueError:
            print("Please enter a valid number")
            continue
    print("You guessed the number!")
