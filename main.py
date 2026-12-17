"""Fastest maze shortest-path solver (Python 3.13, stdlib only).

Reads the single .in file in /input, writes the answers to /output/<same name>.out.
Local override: python3 main.py <input path> <output path>
"""
import os
import sys

# '#' -> 1 (wall), everything else -> 0 (open, unvisited)
_TBL = bytearray(256)
_TBL[35] = 1
_TBL = bytes(_TBL)


def solve(block):
    rows = block.split(b"\n")
    W = len(rows[0]) + 2
    pad = b"#" * (W + 1)
    g = pad + b"##".join(rows) + pad
    s = g.find(b"S")
    e = g.find(b"E")
    if s < 0 or e < 0:
        return -1
    # 0 = unvisited, 1 = wall, 2 = start side, 3 = exit side.
    # Keep a list: bytearray uses less memory but is slower in the hot loop.
    d = list(g.translate(_TBL))
    d[s] = 2
    d[e] = 3
    fa = [s]
    fb = [e]
    # Sum of the two frontier depths, plus the connecting edge.
    distance = 1
    # Expand complete layers. Before the first contact, the visited balls
    # are disjoint; an edge between them must join their current frontiers
    # (an older opposite layer would already have visited this cell).
    # Thus the FIRST contact is shortest, even when layer sizes differ.
    while fa and fb:
        if len(fa) <= len(fb):
            nv = 2
            nxt = []
            ap = nxt.append
            for i in fa:
                j = i - W
                v = d[j]
                if v == 0:
                    d[j] = nv
                    ap(j)
                elif v == 3:
                    return distance
                j = i + W
                v = d[j]
                if v == 0:
                    d[j] = nv
                    ap(j)
                elif v == 3:
                    return distance
                j = i - 1
                v = d[j]
                if v == 0:
                    d[j] = nv
                    ap(j)
                elif v == 3:
                    return distance
                j = i + 1
                v = d[j]
                if v == 0:
                    d[j] = nv
                    ap(j)
                elif v == 3:
                    return distance
            fa = nxt
        else:
            nv = 3
            nxt = []
            ap = nxt.append
            for i in fb:
                j = i - W
                v = d[j]
                if v == 0:
                    d[j] = nv
                    ap(j)
                elif v == 2:
                    return distance
                j = i + W
                v = d[j]
                if v == 0:
                    d[j] = nv
                    ap(j)
                elif v == 2:
                    return distance
                j = i - 1
                v = d[j]
                if v == 0:
                    d[j] = nv
                    ap(j)
                elif v == 2:
                    return distance
                j = i + 1
                v = d[j]
                if v == 0:
                    d[j] = nv
                    ap(j)
                elif v == 2:
                    return distance
            fb = nxt
        distance += 1
    return -1


def main():
    argv = sys.argv
    if len(argv) == 3:
        inp = argv[1]
        outp = argv[2]
    else:
        name = None
        for f in os.listdir("/input"):
            if f.endswith(".in"):
                name = f
                break
        inp = "/input/" + name
        outp = "/output/" + name[:-3] + ".out"
    with open(inp, "rb") as f:
        data = f.read()
    if b"\r" in data:
        data = data.replace(b"\r", b"")
    out = []
    for block in data.split(b"\n\n"):
        block = block.strip(b"\n")
        if block:
            out.append(str(solve(block)))
    with open(outp, "w") as f:
        f.write("\n".join(out) + "\n")


main()
