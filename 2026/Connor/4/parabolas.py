# %%
# %%
from aoc_utils import load_data
from aoc_utils.testing import test_examples

DATASET = "input"
DATA = load_data(__file__, DATASET)

# %%
def get_min_substring_len(barcode: str) -> int:
    for substring_len in range(1, len(barcode)+1):
        valid = True
        for startpoint in range(substring_len):
            current_check = barcode[startpoint]
            cursor = startpoint
            while True:
                if current_check == "?" and barcode[cursor] != "?":
                    current_check = barcode[cursor]
                if barcode[cursor] == current_check or barcode[cursor] == "?":
                    cursor += substring_len
                    if cursor >= len(barcode):
                        break
                else:
                    valid = False
                    break
            if valid:
                continue
            else:
                break
        if valid:
            return substring_len
        else:
            continue

def solve_part_1(data: list[str]) -> int:
    total = 0
    for barcode in data:
        total += get_min_substring_len(barcode)
    return total

def solve_part_2(data: list[str]) -> int:
    single_barcode = ''.join(data)
    return get_min_substring_len(single_barcode)

def solve_puzzle(dataset: str) -> None:
    data = load_data(__file__, dataset)
    print(f"Part 1: {solve_part_1(data)}")
    print(f"Part 2: {solve_part_2(data)}")

# %%
if __name__ == "__main__":
    test_examples(__file__, solve_part_1, {
    "example1": 3,
    "example2": 2,
    "example3": 5,
    "example4": 4,
    "example5": 1,
    "example6": 1
    })
    test_examples(__file__, solve_part_2, {
        "example7": 16
    })

    solve_puzzle("input")




# %%
