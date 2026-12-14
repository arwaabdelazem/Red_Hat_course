def outer():
    def inner(a, b):
        return a + b
    return inner


fn = outer()
print(fn(4, 6))
