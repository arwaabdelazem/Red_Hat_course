nums = [12, 45, 7, 89, 23, 56, 31, 64, 18, 90]
while True:
    val = input("index: ").strip()
    if val == "end":
        break
    try:
        idx = int(val)
        print(nums[idx])
    except ValueError:
        print("enter a number or end")
    except IndexError:
        print("out of range")