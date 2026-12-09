print("1. C to F.         2. km to miles.        3. INR to USD")
choice = input("choose: ")
if choice == "1":
    c = float(input("Celsius: ")); print(c * 9/5 + 32, "F")
elif choice == "2":
    km = float(input("km: ")); print(km * 0.621371, "miles")
elif choice == "3":
    inr = float(input("INR: ")); print("$",inr/92.53)    
else:
    print("Invalid choice")        