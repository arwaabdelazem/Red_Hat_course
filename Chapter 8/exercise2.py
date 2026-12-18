import sys

args = sys.argv[1:]
total_only = False

if args and args[0] == "-t":
    total_only = True
    files = args[1:]
else:
    files = args

tot_lines = tot_words = tot_chars = 0

for fname in files:
    with open(fname, "r", encoding="utf-8") as f:
        lines = f.readlines()
    lc = len(lines)
    wc = sum(len(l.split()) for l in lines)
    cc = sum(len(l) for l in lines)
    tot_lines += lc
    tot_words += wc
    tot_chars += cc
    if not total_only:
        print(f"{fname}: {lc} {wc} {cc}")

if total_only:
    print(f"{tot_lines} {tot_words} {tot_chars}")