def calc ():
    a = float(input("Enter first number:"))
    b = float(input("Enter second number:"))
    opr = input("Enter operation (+, -, *, /, %, **):")
    
     
    if opr == "1":
        return a + b
         
    elif opr == "2":
        return a - b
         
    elif opr == "3":
        return a * b
          
    elif opr == "4":
        return a / b
         
    elif opr == "5":
        return a % b
         
    elif opr == "6":
        return a ** b
            
    else:
        return "Invalid operator"
               

while True:
    result = calc()

    print("Result:", result)

    choice = input("Continue? (yes/no): ")

    if choice == "no":
        print("Calculator closed")
        break
             

                                                              

