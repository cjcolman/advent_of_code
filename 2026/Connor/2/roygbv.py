# %%
from collections import defaultdict
from pathlib import Path

# %%
def make(dataset: str = "input") -> None:
    if dataset not in ["input", "example"] and not dataset.startswith("example"):
        raise ValueError("dataset must be 'input' or 'example'")

    file = Path(__file__).parent / f"{dataset}.txt"
    with open(file, "r", encoding="utf-8") as f:
        data = f.read()

    part_1, part_2 = solve(data)
    label = dataset.title()
    print(f"Part 1 {label}: {part_1}")
    print(f"Part 2 {label}: {part_2}")

# %%
def calculate_distance(data: str, mapping: dict) -> tuple[int, int]:
    distance = 0
    current_stop = "r"
    for stop in data:
        if mapping[stop] > mapping[current_stop]:
            distance += mapping[stop] - mapping[current_stop]
        else:
            distance += 6 - (mapping[current_stop] - mapping[stop])
        current_stop = stop

    return distance

# %%
def maximise_path(data: str, mapping: dict) -> str:
    maximised_path = sorted(data, key=lambda x: mapping[x], reverse=True)
    return "".join(maximised_path)

# %%
def solve(data):
    mapping = {
            "r": 5,
            "o": 0,
            "y": 1,
            "g": 2,
            "b": 3,
            "v": 4
        }
    part_1 = calculate_distance(data, mapping)
    part_2 = calculate_distance(maximise_path(data, mapping), mapping)
    return part_1, part_2

# %%
if __name__ == "__main__":
    make("example1")
    make("example2")
    make("example3")
    make("example4")
    make("example5")
    make("example6")
    make("input")

# %%
