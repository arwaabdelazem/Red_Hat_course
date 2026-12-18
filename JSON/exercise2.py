import json

with open("cyclone.txt", "r") as file:
    text = file.read()

words = text.split()
frequency = {}

for word in words:
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

with open("word_frequency.json", "w") as file:
    json.dump(frequency, file, indent="\t")

most_common = max(frequency, key=frequency.get)

print(most_common, "occurred", frequency[most_common], "times")