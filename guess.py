import random

number=random.randint(1,20)

while True:
    guess=int(input("Enter the number between (1-20):"))
    if guess==number:
        print("congragulation you won!")
        break

    elif guess<number:
        print("Number is small!")
    else:
        print("number is large!")