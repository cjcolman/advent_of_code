# %%
from aoc_utils import load_data
from aoc_utils.testing import test_examples

# %%
def generate_light_map(data: list[str]) -> dict[str: list[str]]:
    light_map = {}
    for line in data:
        light, connections = line.split("-")
        light_map[light] = set(connections.split(","))
        for connection in connections.split(","):
            if connection not in light_map:
                light_map[connection] = set()
            light_map[connection].add(light)
    return light_map

def solve_part_1(data: list[str]):
    pass

def solve_part_2(data: list[str]):
    pass

def solve_puzzle(dataset: str) -> None:
    data = load_data(__file__, dataset)
    print(solve_part_1(data))
    print(solve_part_2(data))

# %%
if __name__ == "__main__":
    print(generate_light_map(load_data(__file__, "example")))
# %%
