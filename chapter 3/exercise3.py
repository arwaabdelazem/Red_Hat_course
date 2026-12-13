seen = set()
dups = 0 
while True:
    val = input().strip()
    if val == "end":
        break
    n = float(val) if "." in val else int(val)
    if n in seen:
        dups += 1
    else:
        seen.add(n)

print(seen)
print(dups)