with open("../input.txt") as file:
    instructions = file.read()

total = 0
cur = 0

for char in instructions:
    target = "roygbv".index(char)
    if cur == target:
        total += 6
    else:
        total += (target - cur) % 6
    cur = target

print(total)

