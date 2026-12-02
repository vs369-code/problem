#1. sum, average and simple interest
a = int(input("First number:"))
b = int(input("Second number: "))
c = int(input("Third number:"))

print("sum =", a+b+c)
print("Average =", (a+b+c) / 3)
print("Sum=", a+b+c)
print("Avergae =", (a+b+c) / 3)

p = float(input("Principal: "))
r = float(input("Rate: "))
t = float(input("Time (years):"))
si = (p * r * t) / 100
print("Simple interest =", si)
