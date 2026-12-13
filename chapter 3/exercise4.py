words = set()

while True:
    line = input()
    if line.strip() == "end":
        break
    for w in line.split():
        words.add(w)

sorted_words = sorted(words)
print(sorted_words)
print(len(sorted_words))