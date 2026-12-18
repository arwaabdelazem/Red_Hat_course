import sys 

for fname in sys.argv[1:]:
    with open(fname, "r", encoding="utf-8") as f:
        lines = f.readlines()
    line_count = len(lines)
    word_count = sum(len(line.split()) for line in lines)
    char_count = sum(len(line) for line in lines)
    print(f"{fname}: {line_count} {word_count} {char_count}")