a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a > b:
    a, b = b, a

total = 0
for i in range(a, b + 1):
    total += i

print(total)