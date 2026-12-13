for row in range(5): 
    start = row * 10
    for n in range(start, start + 10):
        print(f"{n:2d}", end=" ")
        print()
        