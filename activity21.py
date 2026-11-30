import random

print("WELCOME TO THE NUMBER GUESSING GAME!")
print("==============================")

secret_number = random.randint(1, 5)
attempts = 0

player = input("Enter your name ---> ")

while True:
    guess = int(input("Choose a number between 1 and 5 ---> "))
    attempts += 1

    if guess == secret_number:
        print("Congratulations! You got it right!")
        break

    else:
        print("Wrong number! Try again.")
        continue

print(f"Hello {player}, you guessed the correct number in {attempts} attempts!")
