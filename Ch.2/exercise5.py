line = input("Enter numbers separated by spaces: ")
parts = line.split()

for item in parts:
    num = int(item)
    if num > 0:
        print(num)  