with open("input.txt") as file:
    lines = [line.strip() for line in file]

total = 0
for s in lines:
    for p in range(1, len(s) + 1):
        slots = {}
        ok = True
        for i, ch in enumerate(s):
            if ch == "?":
                continue
            r = i % p
            if r not in slots:
                slots[r] = ch
            elif slots[r] != ch:
                ok = False
                break

        if ok:
            total += p
            break


print(total)