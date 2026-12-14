def outer(a, b):
    def inner():
        return a + b
    return inner


fn = outer(4, 6)
print(fn())