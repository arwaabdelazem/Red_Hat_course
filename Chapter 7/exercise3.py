total = 0
while True:
    try:
        raw = input("num: ").strip()
        if raw == "":
            continue
        total += int(raw)
    except ValueError:
        print("not an int")
    except KeyboardInterrupt:
        print("\ninterrupted, still counting")
    except EOFError:
        print()
        break 
    print("sum:", total)