import os
from collections import deque

# Tiny maze shortest path: BFS from S to E in each ASCII maze.
# Input: T, then per maze "R C" and R grid rows over .#SE.
# Output: shortest 4-directional step count, or -1, one per line.

inp = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
name = os.listdir(inp)[0]
tokens = iter(open(os.path.join(inp, name)).read().split())
answers = []
for _ in range(int(next(tokens))):
    rows, cols = int(next(tokens)), int(next(tokens))
    grid = [next(tokens) for _ in range(rows)]
    start = end = None
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "S":
                start = (r, c)
            elif grid[r][c] == "E":
                end = (r, c)
    dist = {start: 0}
    queue = deque([start])
    while queue:
        r, c = queue.popleft()
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in dist and grid[nr][nc] != "#":
                dist[(nr, nc)] = dist[(r, c)] + 1
                queue.append((nr, nc))
    answers.append(str(dist.get(end, -1)))
os.makedirs(out, exist_ok=True)
path = os.path.join(out, name.rsplit(".", 1)[0] + ".out")
with open(path, "w") as f:
    f.write("\n".join(answers) + "\n")
os.chmod(path, 0o644)
