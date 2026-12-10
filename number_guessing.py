import random 
guess = int(input("Enter number:"))
guess1 = random.randint(1, 100)

if guess == guess1:
    print("Correct guess")
 
elif guess != guess1:
    print("Wrong guess and number is", guess1)  
else:
    print("Invalid input")      