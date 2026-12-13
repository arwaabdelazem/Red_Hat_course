val = input("Enter your lucky number: ").strip()

if val.startswith(("+", "-")):
    num_part = val[1:]
else:
    num_part = val  

if num_part.isdigit() and num_part != "":
    print("Valid number")   
else:
    print("Invalid number")