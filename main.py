#!/usr/bin/env python3
"""Futoshiki solver: bitmask candidates, MRV branching, propagation.

Each cell keeps a bitmask of candidate values. Propagation assigns
singletons, eliminates values from row/column peers, applies
hidden singles per row and column, and prunes inequality bounds
(a < b keeps a below b's largest candidate and b above a's
smallest). Branching picks the cell with fewest candidates.
"""
import os
import sys

sys.setrecursionlimit(10000)


def solve_one(n, grid, cons):
    """Solve one puzzle; returns the completed grid."""
    full = (1 << n) - 1
    cand = [[full] * n for _ in range(n)]
    less_than = [[[] for _ in range(n)] for _ in range(n)]  # cells that must be greater
    greater_than = [[[] for _ in range(n)] for _ in range(n)]
    for r1, c1, r2, c2 in cons:
        less_than[r1][c1].append((r2, c2))
        greater_than[r2][c2].append((r1, c1))
    for r in range(n):
        for c in range(n):
            if grid[r][c]:
                cand[r][c] = 1 << (grid[r][c] - 1)

    def propagate(cand):
        changed = True
        while changed:
            changed = False
            for r in range(n):
                for c in range(n):
                    m = cand[r][c]
                    if m == 0:
                        return False
                    if m & (m - 1) == 0:
                        for cc in range(n):
                            if cc != c and cand[r][cc] & m:
                                cand[r][cc] &= ~m
                                changed = True
                                if cand[r][cc] == 0:
                                    return False
                        for rr in range(n):
                            if rr != r and cand[rr][c] & m:
                                cand[rr][c] &= ~m
                                changed = True
                                if cand[rr][c] == 0:
                                    return False
            for r in range(n):
                for c in range(n):
                    m = cand[r][c]
                    lo = (m & -m).bit_length()  # smallest value
                    hi = m.bit_length()  # largest value
                    for r2, c2 in less_than[r][c]:
                        keep = full & (~((1 << lo) - 1))
                        if cand[r2][c2] & ~keep:
                            cand[r2][c2] &= keep
                            changed = True
                            if cand[r2][c2] == 0:
                                return False
                    for r2, c2 in greater_than[r][c]:
                        keep = (1 << (hi - 1)) - 1
                        if cand[r2][c2] & ~keep:
                            cand[r2][c2] &= keep
                            changed = True
                            if cand[r2][c2] == 0:
                                return False
            for unit in _units(n):
                for v in range(n):
                    bit = 1 << v
                    spots = [(r, c) for r, c in unit if cand[r][c] & bit]
                    if not spots:
                        return False
                    if len(spots) == 1:
                        r, c = spots[0]
                        if cand[r][c] != bit:
                            cand[r][c] = bit
                            changed = True
        return True

    def search(cand):
        if not propagate(cand):
            return None
        best = None
        best_count = n + 1
        for r in range(n):
            for c in range(n):
                cnt = bin(cand[r][c]).count("1")
                if 1 < cnt < best_count:
                    best_count = cnt
                    best = (r, c)
        if best is None:
            return cand
        r, c = best
        m = cand[r][c]
        for v in range(n):
            bit = 1 << v
            if m & bit:
                nxt = [row[:] for row in cand]
                nxt[r][c] = bit
                got = search(nxt)
                if got is not None:
                    return got
        return None

    solved = search(cand)
    return [[solved[r][c].bit_length() for c in range(n)] for r in range(n)]


def _units(n):
    units = []
    for r in range(n):
        units.append([(r, c) for c in range(n)])
    for c in range(n):
        units.append([(r, c) for r in range(n)])
    return units


def solve_text(text):
    nums = list(map(int, text.split()))
    if not nums:
        return ""
    pos = 0
    t = nums[pos]
    pos += 1
    out = []
    for _ in range(t):
        n = nums[pos]
        k = nums[pos + 1]
        pos += 2
        grid = []
        for _ in range(n):
            grid.append(nums[pos : pos + n])
            pos += n
        cons = []
        for _ in range(k):
            cons.append(tuple(nums[pos : pos + 4]))
            pos += 4
        solved = solve_one(n, grid, cons)
        for row in solved:
            out.append(" ".join(map(str, row)))
    return "\n".join(out) + "\n"


def main():
    args = sys.argv[1:]
    if len(args) >= 2:
        with open(args[0], "r", encoding="utf-8") as f:
            data = f.read()
        with open(args[1], "w", encoding="utf-8") as f:
            f.write(solve_text(data))
        return
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if os.path.isdir(in_dir):
        os.makedirs(out_dir, exist_ok=True)
        for name in sorted(os.listdir(in_dir)):
            if name.endswith(".in"):
                with open(os.path.join(in_dir, name), "r", encoding="utf-8") as f:
                    data = f.read()
                with open(os.path.join(out_dir, name[:-3] + ".out"), "w", encoding="utf-8") as f:
                    f.write(solve_text(data))
        return
    sys.stdout.write(solve_text(sys.stdin.read()))


if __name__ == "__main__":
    main()
