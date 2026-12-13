low = int(input("Enter the lower limit: "))
high = int(input("Enter the upper limit: "))
step = int(input("Enter the step : "))

if step > 0:
    for n in range(low, high + 1, step):
        print(n)
elif step  < 0:    
    for n in range(low, high - 1, step):
        print(n)    
else:
    print("Step cannot be zero.")   
    