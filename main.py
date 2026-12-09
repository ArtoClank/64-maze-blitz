import os
import sys

# 64-Maze Blitz: fastest exact shortest-path solver for batches of grid mazes.
# Reads /input/<id>.in, writes one answer per maze to /output/<id>.out.
# A step moves up/down/left/right to a non-'#' cell; answer is the fewest
# steps from 'S' to 'E', or -1 when unreachable.
#
# Speed design (measured against the kit's layer-by-layer reference):
#  * one flat bytearray per maze, padded with '#' walls, so neighbours never
#    need a bounds check and rows never run together;
#  * visited is marked in place by overwriting the cell with '#' -- one
#    array access does the wall test and the visited test together;
#  * layer-by-layer BFS with two plain lists (no deque, no distance array,
#    no coordinate tuples); neighbours unrolled, constants bound to locals.
#    Bidirectional BFS was measured and rejected: on 2-D grids the ball
#    grows polynomially, so it saves ~2x nodes at ~2x cost per node, and it
#    loses on corridors and on most reachable mazes (only pocket-unreachable
#    mazes win big, and they are one test out of twelve);
#  * the whole input is read and split once (C speed), rows are copied into
#    the padded grid with slice assignment, S/E found with bytes.find.
# Only the standard library is used. No network, no stdin/stdout in grading.

WALL = 35  # ord('#')
EXIT = 69  # ord('E')


def solve_maze(g, s, e, w):
    wall = 35
    ex = 69
    g[s] = wall
    cur = [s]
    d = 0
    while cur:
        d += 1
        nxt = []
        ap = nxt.append
        for u in cur:
            v = u - 1
            c = g[v]
            if c != wall:
                if c == ex:
                    return d
                g[v] = wall
                ap(v)
            v = u + 1
            c = g[v]
            if c != wall:
                if c == ex:
                    return d
                g[v] = wall
                ap(v)
            v = u - w
            c = g[v]
            if c != wall:
                if c == ex:
                    return d
                g[v] = wall
                ap(v)
            v = u + w
            c = g[v]
            if c != wall:
                if c == ex:
                    return d
                g[v] = wall
                ap(v)
        cur = nxt
    return -1


def solve(data):
    toks = data.split()
    t = int(toks[0])
    i = 1
    out = []
    for _ in range(t):
        r = int(toks[i])
        c = int(toks[i + 1])
        i += 2
        w = c + 2
        g = bytearray(b'#' * ((r + 2) * w))
        base = w + 1
        for rr in range(r):
            row = toks[i]
            i += 1
            g[base + rr * w:base + rr * w + c] = row
        s = g.find(83)  # 'S'
        e = g.find(EXIT)
        out.append(str(solve_maze(g, s, e, w)))
    return ('\n'.join(out) + '\n').encode()


def main():
    try:
        name = os.listdir('/input')[0]
    except OSError:
        # No /input mounted (the listing's stdio sample check): fall back
        # to stdin/stdout. Grading always mounts /input, so this never runs
        # there.
        sys.stdout.write(solve(sys.stdin.buffer.read()).decode())
        return
    with open('/input/' + name, 'rb') as f:
        data = f.read()
    out_name = name[:-3] + '.out' if name.endswith('.in') else name + '.out'
    with open('/output/' + out_name, 'wb') as f:
        f.write(solve(data))


if __name__ == '__main__':
    main()
