from collections import Counter

with open("input.txt", "r") as f:
    puzzle = f.read().splitlines()

counts = Counter(puzzle)

least_common = counts.most_common()[:-3-1:-1]

ans = 1

for count in least_common:
    ans *= int(count[0])
    
print(ans)

