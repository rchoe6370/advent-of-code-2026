with open("input.txt") as file:
    lines = [line.strip() for line in file]

height = len(lines)
width = len(lines[0])

trees = set()
for i in range(height):
    for j in range(width):
        if lines[i][j] == "#":
            trees.add((i, j))

count = 0
limit = min(height, width) - 1
for i, j in trees:
    for a in range(1, limit + 1):
        for b in range(0, limit - a + 1):
            if ((i + a, j + b) in trees and (i + a - b, j + b + a) in trees and (i - b, j + a) in trees):
                count += 1

print(count)