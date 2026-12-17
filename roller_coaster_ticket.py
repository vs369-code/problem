# age <= 18 and height <= 160 then price is 200
# age > 18 and height >= 180 then price is 500
# else wrong output

print("""
-------------Welcome to roller coaster ride----------------------
Ticket prices:
1. Height = 180 and less then your price is 550
2. Height = 180 and more then your price is 500
3. Height = 160 and less then your price is 350
4. Height = 160 and more then your price is 200
""")

age = int(input("Enter age of person :"))
height = int(input("Enter heigh of person in [cm]:"))
amount = int(input("Enter amount:"))
photo_chrg = int(input("Enter amount [1 pic - 15]:"))


if age <= 18 :
    if height <= 160:
        print(f"your total price is {amount}")
    elif height >= 160:
        print(f"your total price is {amount}")
elif age > 18:
    if height >= 180:
        print(f"Price of ticket is {amount}")
    elif height <= 180:
        print (f"Price of ticket is {amount}")

else:
    print("error")        

print(f"Your total charge is {amount+photo_chrg} only")    


                