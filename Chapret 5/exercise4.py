import sys

nums = sys.argv[1:]
total = 0

for x in nums:
    total = total + float(x)

avg = total / len(nums)

print("Sum:", total)
print("Average:", avg)