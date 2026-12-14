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
for i, j in trees:
    max_k = min(height - 1 - i, width - 1 -j)
    for k in range(1, max_k + 1):
        if (i, j + k) in trees and (i + k, j) in trees and (i + k, j + k) in trees:
            count += 1

print(count)