'''while True:
    print("\n--- MENU ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        print("Sum =", a + b)

    elif choice == 2:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        print("Difference =", a - b)

    elif choice == 3:
        print("Thank You!")
        break

    else:
        print("Invalid Choice")'''
'''while True:
    try:
        print("\n1. Square")
        print("2. Cube")
        print("3. Exit")

        choice = int(input("Enter choice: "))

        if choice == 1:
            num = int(input("Enter number: "))
            print("Square =", num ** 2)

        elif choice == 2:
            num = int(input("Enter number: "))
            print("Cube =", num ** 3)

        elif choice == 3:
            print("Program Ended")
            break

        else:
            print("Invalid Choice")

    except ValueError:
        print("Numbers only!")'''
import random

secret = random.randint(1, 10)
attempts = 3

while attempts > 0:
    guess = int(input("Guess Number: "))

    if guess == secret:
        print("Correct!")
        break

    else:
        attempts -= 1
        print("Wrong")
        print("Attempts Left:", attempts)

if attempts == 0:
    print("Game Over")
