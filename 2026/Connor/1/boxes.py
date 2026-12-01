# %%
from collections import defaultdict
from pathlib import Path

# %%
def solve(data: list[str]) -> tuple[int, int]:
    count_map = defaultdict(int)
    for line in data:
        count_map[line] += 1

    sorted_items = sorted(count_map, key=lambda x: count_map[x], reverse=True)
    top_3 = [int(x) for x in sorted_items[:3]]
    top_3_product = top_3[0] * top_3[1] * top_3[2]

    bottom_3 = [int(x) for x in sorted_items[-3:]]
    bottom_3_product = bottom_3[0] * bottom_3[1] * bottom_3[2]
    return top_3_product, bottom_3_product

# %%
def make(dataset: str = "input") -> None:
    if dataset not in {"input", "example"}:
        raise ValueError("dataset must be 'input' or 'example'")

    file = Path(__file__).parent / f"{dataset}.txt"
    with open(file, "r", encoding="utf-8") as f:
        data = f.read().splitlines()

    part_1, part_2 = solve(data)
    label = dataset.title()
    print(f"Part 1 {label}: {part_1}")
    print(f"Part 2 {label}: {part_2}")

# %%
if __name__ == "__main__":
    make("example")
    make("input")
# %%
