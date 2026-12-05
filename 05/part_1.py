from pathlib import Path
from math import floor
from itertools import product

def apply(button: str, current: int) -> int:
    if button.startswith("[*"):
        multiplier = int(button.replace("[*", "").replace("]", ""))
        return current * multiplier

    if button.startswith("[/"):
        multiplier = int(button.replace("[/", "").replace("]", ""))
        return floor(current / multiplier)

    if "->" in button:
        a_str, b_str = button.replace("[", "").replace("]", "").split("->")
        return int(str(current).replace(a_str, b_str))

    if button == "[oct]":
        return int(oct(current).replace("0o", ""))

    if button == "[bksp]":
        if 0 <= current < 10:
            return 0

        return int(str(current)[0:-1])

    return int(str(current) + button.replace("[", "").replace("]", ""))


def solve(filepath: Path) -> int:
    with open(filepath, "r") as fh:
        line = fh.readline().strip()

    buttons = line.split(" ")

    results = set()
    for b1, b2, b3 in product(buttons, buttons, buttons):
        results.add(apply(b3, apply(b2, apply(b1, 0))))

    return sum(results)

assert (got := solve(Path("sample_1.txt"))) == (want := 4268), f"got {got}, wanted {want}"

print("solving...")
print(solve(Path("real_input.txt")))
print("solved!")
