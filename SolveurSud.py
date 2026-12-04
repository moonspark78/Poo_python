FULL = (1 << 9) - 1

def solve(g):
    row, col, box = [0]*9, [0]*9, [0]*9
    
    for r in range(9):
        for c in range(9):
            n = g[r][c]