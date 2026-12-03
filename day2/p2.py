from collections import Counter
from enum import Enum
from pathlib import Path

file_path = Path(__file__).with_name("input.txt")

with open(file_path, "r") as f:
    puzzle = f.read().splitlines()
    
colors = "roygbv"
length = len(colors)

d = {char: idx for idx, char in enumerate(colors)}

counts = dict(Counter(puzzle[0]))
 
ans = 0
last = "r"

order = "rvbgyo"

for char in order:
    
    num = counts.get(char, 0)
    
    if num == 0:
        continue
    
    p_last = d[last]
    p_move = d[char]
    
    ans += p_move - p_last 

    if p_last >= p_move:
        ans += length
    
    num -= 1
    
    ans += length * num
    last = char
    
print(ans)