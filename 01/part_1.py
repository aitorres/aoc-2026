from pathlib import Path

def solve(filename: Path) -> int:
    with open(filename, "r") as fh:
        lines = fh.readlines()

    counts: dict[int, int] = {}

    for line in lines:
        if not line: continue
        idx = int(line.strip())
        counts[idx] = counts.get(idx, 0) + 1

    counts_sorted = sorted(counts.items(), key=lambda t: -t[1])
    keys = counts_sorted[:3]
    return keys[0][0] * keys[1][0] * keys[2][0]

assert solve(Path("sample_1.txt")) == 186276
print(solve(Path("real_1.txt")))
