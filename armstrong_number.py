n = int(input("Number:"))
power = len(str(n))
temp = n
total = 0
while temp > 0:
    digit = temp % 10
    total = total + digit ** power
    temp = temp // 10
if total == n:
    print("Armstrong number")
else:
    print("Not armstrong number")        