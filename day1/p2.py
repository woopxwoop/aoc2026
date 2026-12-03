from collections import Counter
from pathlib import Path

file_path = Path(__file__).with_name("input.txt")

with open(file_path, "r") as f:
    puzzle = f.read().splitlines()
    
counts = Counter(puzzle)

least_common = counts.most_common()[:-3-1:-1]

ans = 1

for count in least_common:
    ans *= int(count[0])
    
print(ans)

