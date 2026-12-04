FULL = (1 << 9) - 1

def solve(g):
    row, col, box = [0]*9, [0]*9, [0]*9
    
    for r in range(9):
        for c in range(9):
            n = g[r][c]
            if n:
                b, bit = (r//3)*3+c//3, 1 << (n-1)
                if row[r]&bit or col[c]&bit or box[b]&bit:
                    return None
                row[r] |= bit; col[c] |= bit; box[b] |= bit
                
    def dfs():
        best = None
        for r in range(9):
            for c in range(9):
                if not g[r][c]:
                    b = (r//3)*3+c//3
                    m = FULL & ~(row[r]|col[c]|box[b])
                    if not m: return False