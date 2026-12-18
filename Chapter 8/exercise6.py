import sys

if len(sys.argv) != 3:
    sys.exit(1)

with open(sys.argv[1], "r", encoding="utf-8") as f1:
    names1 = {line.strip() for line in f1 if line.strip()}

with open(sys.argv[2], "r", encoding="utf-8") as f2:
    names2 = {line.strip() for line in f2 if line.strip()}

common = sorted(names1 & names2)
for name in common:
    print(name)