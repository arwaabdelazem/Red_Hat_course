def sum_and_avg(*args):
    if len(args) == 0:
        return (0, 0)
    total = 0
    for n in args:
        total += n 
    avg = total / len(args)
    return (total, avg)

print(sum_and_avg(10, 20, 30))
