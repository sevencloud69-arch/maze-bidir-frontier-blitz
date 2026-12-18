import os
import sys


def solve(chunk):
    """Shortest S->E path in one maze chunk (bytes, rows joined by LF).

    The grid is copied into a bytearray padded with a one-cell wall border,
    so neighbour checks are plain index arithmetic with no bounds tests and
    no row-wrap cases. Breadth-first search runs from both ends at once,
    always expanding the smaller frontier one whole level at a time; cells
    reached from S are marked 1 and from E are marked 2 in the grid itself,
    so there is no separate visited set, distance table, or heap. The first time
    an expansion touches the other side's mark, the two level counts sum
    to the exact shortest length: before that expansion no cell was
    reachable from both ends within the levels already searched, and the
    touching cell is reachable within one more level. An empty frontier
    on either side means the two regions never meet, so the answer is -1.
    """
    nl = chunk.find(b"\n")
    cols = nl if nl >= 0 else len(chunk)
    rows = chunk.split(b"\n")
    width = cols + 2
    grid = bytearray(b"#" * (width * (len(rows) + 2)))
    off = width + 1
    for row in rows:
        if len(row) == cols:
            grid[off:off + cols] = row
        off += width
    sp = chunk.find(b"S")
    ep = chunk.find(b"E")
    start = (sp // (cols + 1) + 1) * width + sp % (cols + 1) + 1
    goal = (ep // (cols + 1) + 1) * width + ep % (cols + 1) + 1
    grid[start] = 1
    grid[goal] = 2
    front_a = [start]
    front_b = [goal]
    dist_a = 0
    dist_b = 0
    g = grid
    w = width
    while front_a and front_b:
        if len(front_a) <= len(front_b):
            dist_a += 1
            nxt = []
            append = nxt.append
            for u in front_a:
                v = u - 1
                gv = g[v]
                if gv == 46:
                    g[v] = 1
                    append(v)
                elif gv == 2:
                    return dist_a + dist_b
                v = u + 1
                gv = g[v]
                if gv == 46:
                    g[v] = 1
                    append(v)
                elif gv == 2:
                    return dist_a + dist_b
                v = u - w
                gv = g[v]
                if gv == 46:
                    g[v] = 1
                    append(v)
                elif gv == 2:
                    return dist_a + dist_b
                v = u + w
                gv = g[v]
                if gv == 46:
                    g[v] = 1
                    append(v)
                elif gv == 2:
                    return dist_a + dist_b
            front_a = nxt
        else:
            dist_b += 1
            nxt = []
            append = nxt.append
            for u in front_b:
                v = u - 1
                gv = g[v]
                if gv == 46:
                    g[v] = 2
                    append(v)
                elif gv == 1:
                    return dist_a + dist_b
                v = u + 1
                gv = g[v]
                if gv == 46:
                    g[v] = 2
                    append(v)
                elif gv == 1:
                    return dist_a + dist_b
                v = u - w
                gv = g[v]
                if gv == 46:
                    g[v] = 2
                    append(v)
                elif gv == 1:
                    return dist_a + dist_b
                v = u + w
                gv = g[v]
                if gv == 46:
                    g[v] = 2
                    append(v)
                elif gv == 1:
                    return dist_a + dist_b
            front_b = nxt
    return -1


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    if names:
        with open("/input/" + names[0], "rb") as fh:
            data = fh.read()
    else:
        data = sys.stdin.buffer.read()
    if data.strip():
        answers = [str(solve(chunk)) for chunk in data.rstrip(b"\n").split(b"\n\n")]
        out = ("\n".join(answers) + "\n").encode()
    else:
        out = b""
    if names:
        with open("/output/" + names[0].removesuffix(".in") + ".out", "wb") as fh:
            fh.write(out)
    else:
        sys.stdout.buffer.write(out)


main()
