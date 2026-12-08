import random

secret = random.randint(1, 100)
guess = None

while guess != secret:
    guess = int(input("Угадай число: "))
    if guess < secret:
        print("Больше!")
    elif guess > secret:
        print("Меньше!")
    else:
        print("Поздравляю! Ты угадал!")