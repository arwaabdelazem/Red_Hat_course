def custum_sum(*args):
    total = 0
    for n in args:
        total  += n 
        return total

print(custum_sum(2, 5, 10,))
print(custum_sum(1.5, 2.5, 3))
