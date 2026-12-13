start = int(input("Enter the start number: "))
end = int(input("Enter the end number: "))

total = 0
for num in range(start, end + 1):
    total += num    

    print(total)