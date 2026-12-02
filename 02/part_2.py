from pathlib import Path

from typing import Final

PATTERN: Final[str] = "roygbv"
PATTERN_MAXIMUM: Final[str] = "rvobyg"

# a -> b
def distance(a: str, b: str) -> int:
    if a == b:
        return len(PATTERN)

    idx_a = PATTERN.index(a)
    idx_b = PATTERN.index(b)

    return (idx_b - idx_a) % len(PATTERN)

assert(all(
    [
        distance("r", "o") == 1,
        distance("r", "v") == 5,
        distance("v", "v") == 6,
        distance("v", "b") == 5
    ]
))

def solve(filename: Path) -> int:
    with open(filename, "r") as fh:
        line = fh.readline()
    line = line.strip()

    cur = "r"
    total = 0
    visited = set()

    while len(visited) != len(line):
        max_dist, max_idx = -1, -1
        for idx, c in enumerate(line):
            if idx in visited:
                continue

            if (d := distance(cur, c)) > max_dist:
                max_dist = d
                max_idx = idx

        visited.add(max_idx)
        total += max_dist
        cur = line[max_idx]

    return total

assert solve(Path("sample_2_2.txt")) == 32
assert solve(Path("sample_2_3.txt")) == 33
assert solve(Path("sample_2_4.txt")) == 55
assert solve(Path("sample_2_5.txt")) == 103
print(solve(Path("real_2.txt")))
