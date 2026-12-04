from collections.abc import Iterator
from pathlib import Path
from typing import Final

LETTERS: Final[set[str]] = {"r", "g", "b", "v", "o", "y"}

def permutations(size: int) -> Iterator[str]:
    if size == 1:
        for letter in LETTERS:
            yield letter
    elif size > 1:
        for letter in LETTERS:
            for permutation in permutations(size-1):
                yield letter + permutation

def is_applicable_permutation(permutation: str, word: str) -> bool:
    debug = permutation == "rv" and word == "?rv"
    if debug: print("entré")
    for i in range(len(word)):
        idx_perm = i % len(permutation)

        pc, wc = permutation[idx_perm], word[i]

        if wc != "?" and wc != pc:
            return False

    return True

def solve(filename: Path) -> int:
    with open(filename, "r") as fh:
        lines = fh.readlines()

    instructions = 0

    for line in lines:
        line = line.strip()
        if not line: continue

        if set(line) == {"?"} or len(set(line) - {"?"}) ==  1:
            instructions += 1
            continue

        n = len(line)

        # find max potential length (r-l+1)
        l = 0
        while line[l] == "?":
            l += 1

        r = n-1
        while line[r] == "?":
            r -= 1

        max_potential_length = r-l+1
        found = False
        for size in range(2, max_potential_length+1):
            if found: break
            for permutation in permutations(size):
                if is_applicable_permutation(permutation, line):
                    instructions += size
                    found = True
                    break

        if not found: raise RuntimeError(f"no pattern found for {line}")

    return instructions

assert (res := solve(Path("sample_1.txt"))) == 16, f"got {res}, wanted 16"
print(solve(Path("real_input.txt")))
