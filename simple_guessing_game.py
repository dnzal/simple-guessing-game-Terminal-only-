import random

secret_number = random.randint(0, 10)
while True:
    guess = int(input("Guess a number between 0 and 10: "))
    if guess == secret_number:
        print("Congratulations! You guessed the correct number.")
        break
    else:
        print(f"Sorry, that's not correct. Try again.")
        if guess < secret_number:
            print("Hint: The secret number is higher.")
        elif guess > secret_number:
            print("Hint: The secret number is lower.")

