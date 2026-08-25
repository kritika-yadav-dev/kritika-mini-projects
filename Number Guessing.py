import random

secret_number = random.randint(1, 100)

while True:
    guess = int(input("Guess the number (1-100): "))
    if guess == secret_number:
        print("Congratulations ! You guessed the number !")
        break
    elif guess>secret_number:
        print("Number is too high")

    else:
         print("Number is too low")
