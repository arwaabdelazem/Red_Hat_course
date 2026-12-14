def positive(*args, num=0):
    count = 0
    for val in args:
        if val > num:
            count += 1
    return count


print(positive(5, -10, 10, -20, 30, num=0))