def sort_instructions(instructions):
    order = "rvbgyo"
    return sorted(instructions, key=order.index)

with open("../input.txt") as file:
    instructions = file.read()

total = 0
cur = 0

instructions = sort_instructions(instructions)

for char in instructions:
    target = "roygbv".index(char)
    if cur == target:
        total += 6
    else:
        total += (target - cur) % 6
    cur = target

print(total)
