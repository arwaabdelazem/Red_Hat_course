nums = []
while True:
   val = input().strip()
   if val == "end":
     break
   nums.append(float(val) if "." in val else int(val))

   print(nums)
   print(sum(nums))     