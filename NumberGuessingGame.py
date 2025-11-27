import random

num = random.randint(1, 20)

while True:
    guess = int(input("Guess a number (1-20): "))

    if guess == num:
        print("Correct! You Win 🎉")
        break
    elif guess > num:
        print("Too High!")
    else:
        print("Too Low!")