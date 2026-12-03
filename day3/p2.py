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

        for size in range(1, max_size):
            bot = i + size
            right = j + size
            
            if bot >= length or right >= width:
                break
            
            tlc = (i,j)
            trc = (i,right)
            blc = (bot,j)
            brc = (bot, right)
            
            for rot in range(0, size):
                # rotating clockwise
                tl = mat[tlc[0]][tlc[1] + rot]
                tr = mat[trc[0] + rot][trc[1]]
                br = mat[brc[0]][brc[1] - rot]
                bl = mat[blc[0] - rot][blc[1]]
                
                if tl != "#" or tr != "#" or bl != "#" or br != "#":
                    continue
                
                ans += 1
    
print(ans)