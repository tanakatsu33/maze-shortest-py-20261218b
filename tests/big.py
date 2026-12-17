"""Large in-memory checks (no files written): open grids and a long serpentine."""
import time

src = open("main.py").read().rsplit("\nmain()", 1)[0]
ns = {}
exec(src, ns)
solve = ns["solve"]


def grid(R, C, s, e):
    g = [["."] * C for _ in range(R)]
    g[s[0]][s[1]] = "S"
    g[e[0]][e[1]] = "E"
    return "\n".join("".join(r) for r in g).encode()


cases = [
    (grid(2000, 200, (0, 0), (1999, 199)), 1999 + 199),
    (grid(632, 632, (0, 631), (631, 0)), 631 * 2),
    (grid(200, 2000, (100, 1000), (100, 1001)), 1),
    (grid(1, 2000, (0, 0), (0, 1999)), 1999),
    (grid(2000, 1, (1999, 0), (0, 0)), 1999),
]

# serpentine 401x999: wall rows with a gap alternating sides
R, C = 401, 999
g = [["."] * C for _ in range(R)]
for r in range(1, R, 2):
    for c in range(C):
        g[r][c] = "#"
    g[r][C - 1 if (r // 2) % 2 == 0 else 0] = "."
g[0][0] = "S"
g[R - 1][0] = "E"
cases.append(("\n".join("".join(x) for x in g).encode(), (R // 2) * (C - 1) + (R - 1)))

for m, want in cases:
    t = time.perf_counter()
    got = solve(m)
    print(got, want, "OK" if got == want else "FAIL", f"{time.perf_counter() - t:.3f}s")
