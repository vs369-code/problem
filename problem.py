'''
------------------while loop-------------------------
count = 1
while count <= 5:
    print(count)
    count += 1

count = 1
while count <= 5:
    print(count)  
    break  '''

#================for loop ==========================
fruits = ["apple", "banana", "mango"]

for fruit in fruits:
    print(fruit)

for character in "python":
    print(character)    

for i in range(5):
    print(i) 

for i in range(1, 6):
    print(i)

for i in range(1, 10, 2):
    print(i)    

number = int(input("Enter a number:"))
if number < 0:
    print("Negative number")
elif number == 0:
    print("zero")
else:
    print("positive number") 
print("counting from 1 to the entered number")

count = 1
while count <= number:
    print(count)
    count += 1





