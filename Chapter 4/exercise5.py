def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        print("Cannot divide by zero")
        return None
    return a / b


while True:
    print("\n1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Quit")

    choice = input("Choose option: ")
    if choice == "5":
        break

    if choice in ["1", "2", "3", "4"]:
        x = float(input("First number: "))
        y = float(input("Second number: "))

        if choice == "1":
            print("Result:", add(x, y))
        elif choice == "2":
            print("Result:", subtract(x, y))
        elif choice == "3":
            print("Result:", multiply(x, y))
        elif choice == "4":
            ans = divide(x, y)
            if ans is not None:
                print("Result:", ans)
    else:
        print("Wrong choice")