"""
Advent of Code 2015 - Day 13
"""

# %%
from pathlib import Path
from typing import DefaultDict
from itertools import permutations

HERE = Path(__file__).parent
# file = HERE / "example.txt"
file = HERE / "input.txt"

with open(file, "r", encoding="utf-8") as f:
    DATA = f.read().splitlines()

# %%
names = set()
for line in DATA:
    parts = line.split()
    names.add(parts[0])
    names.add(parts[-1][:-1])
names = list(names)

# %% 
happiness_map = DefaultDict(dict)
for line in DATA:
    parts = line.split()
    name1 = parts[0]
    name2 = parts[-1][:-1]
    happiness = int(parts[3])
    if parts[2] == "lose":
        happiness = -happiness
    happiness_map[name1][name2] = happiness

# %%
max_happiness = 0
for name_combo in permutations(names):
    current_happiness = 0
    for i in range(len(name_combo)):
        name1 = name_combo[i-1]
        name2 = name_combo[i]
        current_happiness += happiness_map[name1][name2]
        current_happiness += happiness_map[name2][name1]
    if current_happiness > max_happiness:
        max_happiness = current_happiness

# %%
part_1 = max_happiness
print("Part 1: ", part_1)

# %%
happiness_map["Me"] = {}
for name in names:
    happiness_map["Me"][name] = 0
    happiness_map[name]["Me"] = 0

# %%
names.append("Me")

max_happiness = 0
for name_combo in permutations(names):
    current_happiness = 0
    for i in range(len(name_combo)):
        name1 = name_combo[i-1]
        name2 = name_combo[i]
        current_happiness += happiness_map[name1][name2]
        current_happiness += happiness_map[name2][name1]
    if current_happiness > max_happiness:
        max_happiness = current_happiness

# %%
part_2 = max_happiness
print("Part 2: ", part_2)
# %%
