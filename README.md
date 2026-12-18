# maze-bidir-frontier-blitz

[![make.fun · u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/sevencloud69-arch/maze-bidir-frontier-blitz/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/sevencloud69-arch/maze-bidir-frontier-blitz/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Searching a maze from one end means paying for every dead end the start can reach before it ever sees the exit.
`main.py` instead sends two frontiers out at once — one from S, one from E — always expanding whichever is smaller, level by level, over a wall-padded byte grid where neighbours are bare index arithmetic and the grid itself remembers who visited what.
The instant the frontiers touch, their two level counts add up to the exact shortest path; if either side runs out of frontier, the answer is -1.
In grading it reads the mazes from `/input/<id>.in` and writes one answer per maze to `/output/<id>.out`; by hand, `python3 main.py < sample.txt` does the same.
MIT terms apply, so the two-frontier search can move into other grid solvers freely.
