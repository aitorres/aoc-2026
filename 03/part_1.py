from pathlib import Path

def is_valid_position(pos: tuple[int, int], n: int, map: list[list[str]]) -> bool:
    x, y = pos
    return 0 <= x < n and 0 <= y < n and map[x][y] == "#"

def square_key(corners: list[tuple[int, int]]) -> str:
    return "-".join(["--".join([str(t[0]), str(t[1])]) for t in sorted(corners)])

def find_squares(i: int, j: int, n: int, map: list[list[str]]) -> set[str]:
    found_square_keys = set()
    mov = 0
    while mov < n-i:
        mov += 1
        corners = [
            (i, j),
            (i+mov, j),
            (i, j+mov),
            (i+mov, j+mov),
        ]

        if not all(is_valid_position(corner, n, map) for corner in corners):
            continue

        found_square_keys.add(square_key(corners))

    return found_square_keys

def solve(filename: Path) -> int:
    with open(filename, "r") as fh:
        lines = fh.readlines()

    map = []
    for line in lines:
        clean_line = line.strip()
        if not clean_line: continue

        map.append(list(clean_line))

    n = len(map[0])

    squares: set[str] = set()
    for i in range(n):
        for j in range(n):
            if map[i][j] == "#":
                squares |= find_squares(i, j, n, map)

    return len(squares)

assert (res := solve(Path("sample_1.txt"))) == 1, f"got {res}"
assert (res := solve(Path("sample_2.txt"))) == 1, f"got {res}"
assert (res := solve(Path("sample_3.txt"))) == 1, f"got {res}"
assert (res := solve(Path("sample_4.txt"))) == 1, f"got {res}"
assert (res := solve(Path("sample_5.txt"))) == 2, f"got {res}"
assert (res := solve(Path("sample_6.txt"))) == 2, f"got {res}"
assert (res := solve(Path("sample_7.txt"))) == 2, f"got {res}"
assert (res := solve(Path("sample_8.txt"))) == 2, f"got {res}"
assert (res := solve(Path("sample_9.txt"))) == 5, f"got {res}"
assert (res := solve(Path("sample_10.txt"))) == 30, f"got {res}"
print(solve(Path("real_input.txt")))
