from collections import Counter

with open("input.txt", "r") as f:
    puzzle = f.read().splitlines()

counts = Counter(puzzle)

ans = 1

for count in counts.most_common(3):
    ans *= int(count[0])
    
print(ans)