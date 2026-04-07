import random

def guss_num():
    number=random.randint(1,50)
    while True:
        guess = int(input("Guess a number (1-100): "))

        if guess==number:
            print("is correct")
        elif guess < number:
            print("is low")
        else:
            print("is  high")
(guss_num())