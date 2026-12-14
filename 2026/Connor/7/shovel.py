# %%
from aoc_utils import load_data
from aoc_utils.testing import test_examples

# %%
def parse_data(data):
    location_map = {}
    for line in data:
        location_map[line.split()[0]] = ' '.join(line.split()[1:])
    return location_map

def get_offset(loc_str: str) -> tuple:
    s = loc_str.split(" ")
    return s[3], int(s[1].split(',')[0]), int(s[1].split(',')[1])

def get_between(loc_str: str) -> tuple:
    s = loc_str.split(" ")
    return s[2], s[4]

def get_absolute(loc_str: str) -> tuple:
    s = loc_str.split(" ")
    return int(s[2].split(',')[0]), int(s[2].split(',')[1])

def get_coords(location: str, location_map: dict) -> tuple[int, int]:
    loc_str = location_map[location]
    if "from" in loc_str:
        new_loc, dx, dy = get_offset(loc_str)
        loc_coords = get_coords(new_loc, location_map)
        return loc_coords[0] + dx, loc_coords[1] + dy

    elif "between" in loc_str:
        location1, location2 = get_between(loc_str)
        x1, y1 = get_coords(location1, location_map)
        x2, y2 = get_coords(location2, location_map)
        return (x1+x2)/2, (y1+y2)/2

    else:
        return get_absolute(loc_str)

def solve_part_1(location_map: dict) -> tuple[int, int]:
    return get_coords("SHOVEL", location_map)

def solve_part_2() -> None:
    pass

def solve_puzzle(dataset: str) -> None:
    data = load_data(__file__, dataset)
    location_map = parse_data(data)
    print(f"Part 1: {solve_part_1(location_map)}")
    print(f"Part 2: {solve_part_2()}")

# %%
if __name__ == "__main__":
    test_examples(
        __file__,
        solve_part_1,
        {
            "example": (10185,13797)
        },
        parser=parse_data
    )
    solve_puzzle("input")
# %%
