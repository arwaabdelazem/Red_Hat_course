freq = {}

while True:
    line = input()
    if line.strip() == "end":
        break
    for w in line.split():
        freq[w] = freq.get(w, 0) + 1

by_word = sorted(freq.items(), key=lambda x: x[0])
by_count = sorted(freq.items(), key=lambda x: x[1])

print("Sorted by word:", by_word)
print("Sorted by count:", by_count)