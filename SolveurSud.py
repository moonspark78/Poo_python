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
                    if best is None or m.bit_count() < best[0]:
                        best = (m.bit_count(), r, c, b, m)
        if best is None: return True
        _, r, c, b, m = best
        while m:
            bit = m & -m; m ^= bit; g[r][c] = bit.bit_length()
            row[r] |= bit; col[c] |= bit; box[b] |= bit
            if dfs(): return True
            row[r] ^= bit; col[c] ^= bit; box[b] ^= bit
            g[r][c] = 0
        return False

    return g if dfs() else None

if __name__ == "__main__":
    g = [[int(x) for x in s] for s in (
        "530070000", "600195000", "098000060", "800060003",
        "400803001", "700020006", "060000280", "000419005",
        "000080079")]
    answer = solve(g)
    print("\n".join(" ".join(map(str, r)) for r in answer) if answer else "No solution") 