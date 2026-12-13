val = input("Enter your lucky number: ").strip()

if val.isdigit(("+", "-")):
    num_part = val[1:] 

else:
    num_part = val

if num_part.isdigit() and num_part != "":
    digits_count = len(num_part.lstrip("0")) or 1
    print(f"Valid number with {digits_count} digits")
else:
    print("Invalid number")