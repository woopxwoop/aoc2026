from collections import Counter
from pathlib import Path

file_path = Path(__file__).with_name("input.txt")

with open(file_path, "r") as f:
    puzzle = f.read().splitlines()

counts = Counter(puzzle)

ans = 1

for count in counts.most_common(3):
    ans *= int(count[0])
    
print(ans)