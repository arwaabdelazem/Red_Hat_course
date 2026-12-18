import sys

counts = {}

for fname in sys.argv[1:]:
    with open(fname, "r", encoding="utf-8") as f:
        for line in f:
            name = line.strip()
            if name:
                counts[name] = counts.get(name, 0) + 1

for name, count in counts.items():
    print(f"{name}: {count}")