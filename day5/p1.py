from pathlib import Path

file_path = Path(__file__).with_name("input.txt")

with open(file_path, "r") as f:
    puzzle = f.read().splitlines()

commands = puzzle[0].split()

num = "0"

def octal():
    global num
    num = str(format(int(num, 10), 'o'))

def bksp():
    global num
    if len(num) > 1: 
        num = num[:-1]
    else:
        num = "0"

def A(A:str):
    global num
    if num == "0":
        num = A
    else:
        num += A

def mult(A:str):
    global num
    num = str(int(num) * int(A))

def div(A:str):
    global num
    num = str(int(num) // int(A))

def replace(A:str, B:str):
    global num
    num = num.replace(A, B)

from enum import Enum

class Command(Enum):
    A = 0
    mult = 1
    div = 2
    replace = 3
    octal = 4
    bksp = 5


func_cmds = []
for c in commands:    
    cmd = Command.A
    a = c[1:2]
    b = 0
    
    if "bksp" in c:
        cmd = Command.bksp
    if "oct" in c:
        cmd = Command.octal
    if "/" in c:
        cmd = Command.div
        a = c[-2:-1]
    if "*" in c:
        cmd = Command.mult
        a = c[-2:-1]
    if "->" in c:
        cmd = Command.replace
        a = c[1:2]
        b = c[-2:-1]
    
    func_cmds.append((cmd, a, b))

def execute(c):
    a = c[1]
    b = c[2]
    match(c[0]):
        case Command.A:
            A(a)
        case Command.mult:
            mult(a)
        case Command.div:
            div(a)
        case Command.replace:
            replace(a, b)
        case Command.octal:
            octal()
        case Command.bksp:
            bksp()
    
seen = set()

from itertools import product

for p in list(product(func_cmds, repeat=3)):
    for c in p:
        execute(c)
    seen.add(num)
    num = "0"
    
ans = 0

for n in seen:
    print(n)
    ans += int(n)
        
print(ans)




        
        