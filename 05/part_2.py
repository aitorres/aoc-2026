from pathlib import Path
from math import floor
from itertools import product

def apply(button: str, current: int) -> int:
    if button.startswith("[*"):
        multiplier = int(button.replace("[*", "").replace("]", ""))
        maybe_result = current * multiplier
        if maybe_result > 9999:
            return current
        return maybe_result

    if button.startswith("[/"):
        multiplier = int(button.replace("[/", "").replace("]", ""))
        maybe_result = floor(current / multiplier)
        if maybe_result > 9999:
            return current
        return maybe_result

    if "->" in button:
        a_str, b_str = button.replace("[", "").replace("]", "").split("->")
        maybe_result = int(str(current).replace(a_str, b_str))
        if maybe_result > 9999:
            return current
        return maybe_result

    if button == "[oct]":
        maybe_result = int(oct(current).replace("0o", ""))
        if maybe_result > 9999:
            return current
        return maybe_result

    if button == "[bksp]":
        if 0 <= current < 10:
            return 0

        maybe_result = int(str(current)[0:-1])
        if maybe_result  > 9999:
            return current
        return maybe_result

    maybe_result = int(str(current) + button.replace("[", "").replace("]", ""))
    if maybe_result  > 9999:
        return current
    return maybe_result


def solve(filepath: Path) -> int:
    with open(filepath, "r") as fh:
        line = fh.readline().strip()

    buttons = line.split(" ")

    results = set()
    last_len_results = 0
    presses = 1

    while True:
        button_combinations = [buttons] * presses

        for possible_buttons in product(*button_combinations):
            r = 0
            for b in possible_buttons:
                r = apply(b, r)
            results.add(r)

        print(f"After {presses} presses, I have {len(results)} results")
        if last_len_results == len(results):
            break

        last_len_results = len(results)
        presses += 1

    return sum(results)

assert (got := solve(Path("sample_1.txt"))) == (want := 35332647), f"got {got}, wanted {want}"

print("solving...")
print(solve(Path("real_input.txt")))
print("solved!")
