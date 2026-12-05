from pathlib import Path
from math import floor
from itertools import product
from typing import Tuple

Operation = tuple[str, int | str] | tuple[str, str, str]

def parse(button: str) -> Operation:
    if button.startswith("[*"):
        return ("mul", int(button[2:-1]))

    if button.startswith("[/"):
        return ("div", int(button[2:-1]))

    if button == "[oct]":
        return ("oct", 0)

    if button == "[bksp]":
        return ("bksp", 0)

    if "->" in button:
        a, b = button[1:-1].split("->")
        return ("replace", a, b)

    return ("append", button[1:-1])

def apply(operation: Operation, current: int) -> int:
    op = operation[0]

    if op == "mul":
        assert isinstance(operation[1], int)
        result = current * operation[1]
    elif op == "div":
        assert isinstance(operation[1], int)
        result = current // operation[1]
    elif op == "oct":
        result = int(oct(current)[2:])
    elif op == "replace":
        assert len(operation) == 3
        a, b = operation[1], operation[2]
        result = int(str(current).replace(a, b))
    elif op == "bksp":
        result = current // 10
    else:
        assert isinstance(operation[1], str)
        result = int(str(current) + operation[1])

    return result if result <= 9999 else current

def solve(filepath: Path) -> int:
    with open(filepath, "r") as fh:
        line = fh.readline().strip()

    buttons = [parse(button) for button in line.split()]

    results = {0}

    presses = 0
    while True:
        next_results = {
            apply(button, current)
            for current in results
            for button in buttons
        }

        if next_results == results:
            break

        results = next_results
        print(f"After {presses} presses, I have {len(results)} results")

    return sum(results)

assert (got := solve(Path("sample_1.txt"))) == (want := 35332647), f"got {got}, wanted {want}"

print("solving...")
print(solve(Path("real_input.txt")))
print("solved!")
