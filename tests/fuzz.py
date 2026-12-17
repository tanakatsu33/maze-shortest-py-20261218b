"""Random cross-check of main.solve against a plain BFS (in memory, no files written)."""
import random
from collections import deque

src = open("main.py").read().rsplit("\nmain()", 1)[0]
ns = {}
exec(src, ns)
solve = ns["solve"]


def ref(rows):
    R, C = len(rows), len(rows[0])
    for r in range(R):
        for c in range(C):
            if rows[r][c] == "S":
                s = (r, c)
    dist = {s: 0}
    q = deque([s])
    while q:
        r, c = q.popleft()
        if rows[r][c] == "E":
            return dist[(r, c)]
        for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if 0 <= nr < R and 0 <= nc < C and rows[nr][nc] != "#" and (nr, nc) not in dist:
                dist[(nr, nc)] = dist[(r, c)] + 1
                q.append((nr, nc))
    return -1


rng = random.Random(12345)
for it in range(20000):
    R = rng.randint(1, 12)
    C = rng.randint(1, 12)
    if R * C < 2:
        continue
    p = rng.random()
    g = [["#" if rng.random() < p else "." for _ in range(C)] for _ in range(R)]
    cells = rng.sample(range(R * C), 2)
    g[cells[0] // C][cells[0] % C] = "S"
    g[cells[1] // C][cells[1] % C] = "E"
    rows = ["".join(x) for x in g]
    a = solve("\n".join(rows).encode())
    b = ref(rows)
    if a != b:
        print("MISMATCH", a, b)
        print("\n".join(rows))
        raise SystemExit(1)
print("fuzz OK")
