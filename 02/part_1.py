from pathlib import Path

from typing import Final

PATTERN: Final[str] = "roygbv"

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

    cur = "r"
    total = 0
    for c in line.strip():
        total += distance(cur, c)
        cur = c

    return total

assert solve(Path("sample_2.txt")) == 16
print(solve(Path("real_2.txt")))
