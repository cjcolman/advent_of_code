# %%
from aoc_utils import load_data
from aoc_utils.testing import test_examples
from itertools import product

# %%
def display_append(display: int, A: int) -> int:
    if display == 0:
        return A
    else:
        out = str(display) + (str(A))
        if len(out) > 4:
            return display
        else:
            return int(out)

def display_multiply(display: int, A: int) -> int:
    if display == 0:
        return 0
    else:
        if len(str(display*A)) > 4:
            return display
        else: 
            return display*A

def display_divide(display: int, A: int) -> int:
    return display // A

def display_replace(display: int, A: int, B: int) -> int:
    display_str = str(display)
    A_str = str(A)
    B_str = str(B)
    return int(display_str.replace(A_str, B_str))

def display_oct(display: int) -> int:
    out = oct(display)[2:]
    if len(out) > 4:
        return display
    else:
        return int(out)

def display_bksp(display: int) -> int:
    if len(str(display)) == 1:
        return 0
    else:
        return int(str(display)[:-1])

def execute_commands(commands: list[str], display: int = 0) -> int:
    for command in commands:
        if "*" in command:
            A = command[2]
            display = display_multiply(display, int(A))
        elif "/" in command:
            A = command[2]
            display = display_divide(display, int(A))
        elif "->" in command:
            A, B = command[1], command[4]
            display = display_replace(display, int(A), int(B))
        elif "oct" in command:
            display = display_oct(display)
        elif "bksp" in command:
            display = display_bksp(display)
        else:
            A = command[1]
            display = display_append(display, int(A))
    return display

def get_possible_commands(buttons: list[str]) -> list[list[str]]:
    """Get all possible button presses for the microwave. Up to three presses (including 1 press and 2 presses). Button order matters!"""
    possible_commands = []
    for i in range(1, 4):
        possible_commands.extend(product(buttons, repeat=i))
    return possible_commands

def parse_input(data: list[str]) -> list[str]:
    return data[0].split()

def solve_part_1(data: list[str]) -> int:
    solutions = set()
    for commands in get_possible_commands(data):
        solutions.add(execute_commands(commands))
    return sum(solutions)

def get_reachable_displays(start: int=0, data: list[str]=None):
    visited = {start}
    stack = [start]

    while stack:
        current = stack.pop()
        for button in data:
            next_num = execute_commands([button], display=current)
            if next_num not in visited:
                visited.add(next_num)
                stack.append(next_num)

    return visited

def solve_part_2(data: list[str]):
    visited = get_reachable_displays(start=0, data=data)
    return sum(visited)

def solve_puzzle(dataset: str) -> None:
    data = parse_input(load_data(__file__, dataset))
    print(f"Part 1: {solve_part_1(data)}")
    print(f"Part 2: {solve_part_2(data)}")




# %%
if __name__ == "__main__":
    test_examples(
        __file__,
        solve_part_1,
        {
            "example1": 4268
        },
        parser=parse_input
    )
    test_examples(
        __file__,
        solve_part_2,
        {
            "example1": 35332647
        },
        parser=parse_input
    )
    solve_puzzle("input")

# %%