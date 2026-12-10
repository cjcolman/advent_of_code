# %%
from collections import defaultdict
from itertools import permutations

from aoc_utils import load_data
from aoc_utils.testing import test_examples

# %%
def generate_light_map(data: list[str]) -> dict[str: list[str]]:
    light_map = defaultdict(set)
    for line in data:
        light_id, connections = line.split("-")
        connections = connections.split(",")
        for connection in connections:
            light_map[light_id].add(connection)
            light_map[connection].add(light_id)
    return light_map

def get_corners(light_map: dict[set]) -> list[str]:
    corners = []
    for light in light_map:
        if len(light_map[light]) == 2:
            corners.append(light)
    return corners

def get_light_distances(light_map: dict[set], startpoint: str) -> set:
    visited = {startpoint}
    distances = {startpoint: 0}
    stack = [startpoint]
    while stack:
        current_light = stack.pop()
        current_distance = distances[current_light] + 1
        for next_light in light_map[current_light]:
            if (next_light not in visited) or (next_light in visited and distances[next_light] > current_distance):
                visited.add(next_light)
                stack.append(next_light)
                distances[next_light] = current_distance
    return distances

def dict_to_set(in_dict: dict) -> set:
    out = set()
    for key in in_dict:
        out.add((key, in_dict[key]))
    return out

def solve_part_1(data: list[str]):
    light_map = generate_light_map(data)
    corners = get_corners(light_map)
    distance_set_a = dict_to_set(get_light_distances(light_map, corners[0]))
    distance_set_b = dict_to_set(get_light_distances(light_map, corners[1]))
    distance_set_c = dict_to_set(get_light_distances(light_map, corners[2]))
    centre = distance_set_a & distance_set_b & distance_set_c
    return int(list(centre)[0][0])


def solve_part_2(data: list[str], known_lights: dict[tuple], target_light: str) -> tuple:
    light_map = generate_light_map(data)
    corners = get_corners(light_map)
    all_distances = defaultdict(list)
    for corner in corners:
        distances = get_light_distances(light_map, corner)
        for light_id in distances:
            all_distances[light_id].append(distances[light_id])
    
    reference_light = known_lights["1"] # (x_1,y_1)
    valid_orderings = []
    for permutation in permutations([0,1,2,3]):
        valid = True
        for other_light in known_lights:
            if other_light == "1":
                continue
            

    


def solve_puzzle(dataset: str, known_lights: dict[tuple], target_light: str) -> None:
    data = load_data(__file__, dataset)
    print("Part 1:", solve_part_1(data))
    print("Part 2:", solve_part_2(data, known_lights, target_light))

# %%
if __name__ == "__main__":
    test_examples(
        __file__,
        solve_part_1,
        {
            "example":6
        }
    )
    known_lights = {
        "1": (47,30),
        "2": (29,59),
        "3": (56,35),
    }
    target_light = "2026"
    solve_puzzle("input", known_lights, target_light)
# %%
