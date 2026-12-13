
import random

secret_number = random.randint(1, 20)

n = int(input("Maximum number of attempts: "))
guess = int(input("Guess a number between 1 and 20: "))

attempt = 1

while guess != secret_number and attempt < n:
    if guess < secret_number:
        print("Your guess is too low!")
    elif guess > secret_number:
        print("Your guess is too high!")

    guess = int(input("Guess again: "))
    attempt += 1

if guess == secret_number:
    print("Congratulations! You guessed correctly!")
    print(f"It took you {attempt} attempts.")
else:
    print("Game Over!")
    print(f"The secret number was {secret_number}.")
    print(f"You used {attempt} attempts.")
