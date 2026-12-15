with open("input.txt") as file:
    s = "".join(line.strip() for line in file)

known = [(i, ch) for i, ch in enumerate(s) if ch != "?"]

for p in range(1, len(s) + 1):
    slots = {}
    ok = True
    for i, ch in known:
        r = i % p
        if r not in slots:
            slots[r] = ch
        elif slots[r] != ch:
            ok = False
            break
    if ok:
        print(p)
        break