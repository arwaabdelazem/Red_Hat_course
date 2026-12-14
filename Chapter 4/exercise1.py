def get_positive_int():
   vel = input("Enter a positive integer: ")
   if vel.isdigit():
      num = int(vel)
      if num > 0:
         return num
      else:
         return 0 
   else:
         return 0

result = get_positive_int()

if result == 0:
   print("You did not enter a positive integer.")
else:
   print(result)