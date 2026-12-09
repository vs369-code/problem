import random
import datetime

def greeting():
    print("Jarvis: Hello, sir. System online ")

def show_time():
    now = datetime.datetime.now()
    print("Current time:", now.strftime("%H:%M:%S"))

def calculator():
    a = float(input("Enter first number: "))
    opr = input("Enter operator (+, -, *, /):")
    b = float(input("Enter second number: "))

    if opr == "+":
        print(a + b)
    elif opr == "-":
        print(a - b)
    elif opr == "/" and b != 0:
        print(a / b)
    else:
        print("Invalid operation")

def guess_number():
    secret = random.randint(1, 10)
    guess = int(input("Guess a number (1-10): "))

    if guess == secret:
        print("Correct, sir!")
    else:
        print("Incorrect. The number was", secret)
greeting()

while True:
    print("\n1. Show time")
    print("2. Calculator")
    print("3. Guessing game")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        show_time()
    elif choice == "2":
        calculator()
    elif choice == "3":
        guess_number()
    elif choice == "4":
        print("Shutting down. Goodbye, Sir.")
        break
    else:
        print("Invalid choice")        



