def outer():
    return lambda a, b: a + b


add_fn = outer()
print(add_fn(7, 8))