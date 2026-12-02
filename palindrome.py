n = int(input("Number:"))
temp = n
while temp > 0:
    digit = temp % 10
    rev = rev * 10 + digit
    temp = temp // 10
if rev == n:
    print("Palindrome")
else:
    print("not palindrome")
        
