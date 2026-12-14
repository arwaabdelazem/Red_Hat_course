def formarat_(words):
    if len(words) == 0:
        return 0
    width = max(len(word) for word in words)

    for word in words:
        print(word.rjust(width))

    return width 

words = ["Python", "Java", "C++", "Programming"]
format_text(words)