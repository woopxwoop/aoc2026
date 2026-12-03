from pathlib import Path

file_path = Path(__file__).with_name("input.txt")

with open(file_path, "r") as f:
    puzzle = f.read().splitlines()
    
mat = [line for line in puzzle]

length = len(mat)
width = len(mat[0])

max_size = min(length, width)

ans = 0

for i, line in enumerate(mat):
    for j, char in enumerate(line):
        
        if char != "#":
            continue
        
        for size in range(1, max_size):
            bot = i + size
            right = j + size
            
            if bot >= length or right >= width:
                break
            
            tr = mat[i][right]
            bl = mat[bot][j]
            br = mat[bot][right]
            
            if tr != "#" or bl != "#" or br != "#":
                continue
            
            ans += 1
    
print(ans)