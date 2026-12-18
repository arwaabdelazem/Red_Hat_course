import sys

if len(sys.argv) == 3:
    src = sys.argv[1]
    dst = sys.argv[2]
else:
    src = input("Input file: ")
    dst = input("Output file: ")

with open(src, "r", encoding="utf-8") as fin, open(dst, "w", encoding="utf-8") as fout:
    while True:
        line = fin.readline()
        if not line:
            break
        fout.write(line)