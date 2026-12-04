from pathlib import Path

file_path = Path(__file__).with_name("input.txt")

with open(file_path, "r") as f:
    puzzle = f.read().splitlines()

def solve(input: str) -> int:
    
    N = len(input)
        
    # check for every batch size
    for i in range(1, N):
        
        l = [None] * i
        j = 0
        
        ok = True
        
        while j < N:
                        
            for k in range(0, i):
                if j + k >= N:
                    break
                
                if input[j + k] == "?":
                    continue
                
                if l[k] == None:
                    l[k] = input[j + k]
                    continue
                    
                if l[k] != input[j + k]:
                    ok = False
                    break
            
            if not ok:
                break
            
            # increment in batches of size i
            j += i
        
        # if passed for current i, that is the lowest batch size
        if ok:
            return i
    
    return N
            
ans = 0

for line in puzzle:
    ans += solve(line)
    
print(ans)




        
        