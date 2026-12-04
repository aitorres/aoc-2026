from pathlib import Path


def is_valid_size_for_permutation(size: int, word: str) -> bool:
    # pattern[i] -> allowed chars in permutation[i]
    pattern = ["?"] * size

    for i, wc in enumerate(word):
        if wc == "?":
            continue

        idx = i % size

        if pattern[idx] == "?":
            pattern[idx] = wc
        elif pattern[idx] != wc:
            return False

    print(f"pattern: {''.join(pattern)}")
    return True

def solve(filename: Path) -> int:
    with open(filename, "r") as fh:
        megaline = "".join(
            line.strip()
            for line in fh
            if line.strip()
        )

    characters = set(megaline)
    real_characters = characters - {"?"}
    n_real_characters = len(real_characters)
    if characters == {"?"} or n_real_characters ==  1:
        return 1

    n = len(megaline)

    # find max potential length (r-l+1)
    l = 0
    while megaline[l] == "?":
        l += 1

    r = n-1
    while megaline[r] == "?":
        r -= 1

    max_potential_length = r-l+1
    min_potential_length = n_real_characters
    for size in range(min_potential_length, max_potential_length+1):
        print(f"testing size: {size}")
        if is_valid_size_for_permutation(size, megaline):
            return size

    raise RuntimeError(f"no pattern found for {megaline}")

print("testing...")
assert (res := solve(Path("sample_2.txt"))) == 16, f"got {res}, wanted 16"
print("solving...")
print(solve(Path("real_input.txt")))
print("goodbye!")
