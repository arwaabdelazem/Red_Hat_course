text = input("Enter a sentence: ")

if text:
    first = text[0]
    last  = text[-1]

    print(first, text.count(first))
    print(last, text.count(last))

else:
    print("Empty sentence")