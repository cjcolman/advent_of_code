# %%
from pathlib import Path

# %%
def solve_part_1(data: list[str]) -> int:
    squares = 0
    for i in range(len(data[0])):
        for j in range(len(data)):
            try:
                if data[i][j] == "#":
                    squares += get_all_squares_with_common_tl(i, j, data)
            except:
                continue
    return squares

def get_all_squares_with_common_tl(i_tl: int, j_tl: int, data: list[str]) -> int:
    total_squares = 0
    i_br = i_tl
    j_br = j_tl
    while True:
        i_br += 1
        j_br += 1
        try:
            if data[i_br][j_br] == "#":
                if data[i_tl][j_br] == "#" and data[i_br][j_tl] == "#":
                    total_squares += 1
            else:
                continue
        except:
            return total_squares
        

def solve_part_2(data: list[str]) -> int:
    all_squares = set()
    for i in range(len(data)):
        for j in range(len(data[0])):
            try:
                if data[i][j] == "#":
                    squares = get_all_squares_with_common_tl_angled(i, j, data)
                    all_squares.update(squares)
            except:
                continue
    return len(all_squares)

def get_all_squares_with_common_tl_angled(i_1, j_1, data):
    current_squares = set()
    for i_2 in range(len(data)):
        for j_2 in range(len(data[0])):
            if i_2 == i_1 and j_2 == j_1:
                continue
            elif data[i_2][j_2] == "#":
                k = i_2 - i_1
                l = j_2 - j_1
                i_3 = i_1 - l
                j_3 = j_1 + k
                i_4 = i_1 - l + k
                j_4 = j_1 + k + l
                if 0 <= i_3 < len(data) and 0 <= j_3 < len(data[0]) and 0 <= i_4 < len(data) and 0 <= j_4 < len(data[0]):
                    pass
                else:
                    continue
                if data[i_3][j_3] == "#" and data[i_4][j_4] == "#":
                    square = [(i_1, j_1), (i_2, j_2), (i_3, j_3), (i_4, j_4)]
                    current_squares.add(tuple(sorted(square)))
    return current_squares



def run_test(dataset: str, part: int, expected_value: int):
    file = Path(__file__).parent / f"{dataset}.txt"

    with open(file, "r", encoding="utf-8") as f:
            data = f.read().splitlines()

    if part == 1:
         answer = solve_part_1(data)

    elif part == 2:
         answer = solve_part_2(data)

    label = dataset.title()
    if answer == expected_value:
         print(f"Test {label} Part {part} Passed")
    else:
         print(f"Test {label} Part {part} Failed: Expected {expected_value}, got {answer}")

def run_all_tests():
    run_test("example1", part=1, expected_value=1)
    run_test("example2", part=1, expected_value=1)
    run_test("example3", part=1, expected_value=1)
    run_test("example4", part=1, expected_value=1)
    run_test("example5", part=1, expected_value=2)
    run_test("example6", part=1, expected_value=2)
    run_test("example7", part=1, expected_value=2)
    run_test("example8", part=1, expected_value=2)
    run_test("example9", part=1, expected_value=5)
    run_test("example10", part=1, expected_value=30)

    run_test("example11", part=2, expected_value=1)
    run_test("example12", part=2, expected_value=1)
    run_test("example13", part=2, expected_value=1)
    run_test("example14", part=2, expected_value=1)
    run_test("example15", part=2, expected_value=6)
    run_test("example16", part=2, expected_value=6)
    run_test("example17", part=2, expected_value=5)
    run_test("example18", part=2, expected_value=196)

def make(dataset):
    file = Path(__file__).parent / f"{dataset}.txt"
    
    with open(file, "r", encoding="utf-8") as f:
        data = f.read().splitlines()

    label = dataset.title()
    print(f"Part 1 {label}: ", solve_part_1(data))
    print(f"Part 2 {label}: ", solve_part_2(data))

# %%
if __name__ == "__main__":
    run_all_tests()
    make("input")


# %%
