from enum import Enum
from pathlib import Path

file_path = Path(__file__).with_name("input.txt")

with open(file_path, "r") as f:
    puzzle = f.read().splitlines()
    
colors = "roygbv"
length = len(colors)

d = {char: idx for idx, char in enumerate(colors)}

ans = 0
last = "r"

for char in puzzle[0]:
    p_last = d[last]
    p_move = d[char]
    
    if p_last >= p_move:
        ans += length
        
    ans += p_move - p_last 
    last = char
    
    
print(ans)