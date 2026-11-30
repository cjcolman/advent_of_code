# %%
class Reindeer():
    def __init__(self, speed, flytime, resttime):
        self.speed = speed
        self.flytime = flytime
        self.resttime = resttime
        self.isflying = True
        self.distance = 0
        self.timeflying = 0
        self.timeresting = 0

    def __iterate__(self):
        if self.isflying:
            self.timeflying += 1
            self.distance += self.speed
            if self.timeflying == self.flytime:
                self.isflying = False
                self.timeresting = 0

        else:
            self.timeresting += 1
            if self.timeresting == self.resttime:
                self.isflying = True
                self.timeflying = 0

    def race(self, time):
        for _ in range(time):
            self.__iterate__()
        return self.distance

# %%
from pathlib import Path

HERE = Path(__file__).parent
file = HERE / "input.txt"

with open(file, "r", encoding="utf-8") as f:
    DATA = f.read().splitlines()

# %%
max_dist = 0
for line in DATA:
    speed = int(line.split()[3])
    flytime = int(line.split()[6])
    resttime = int(line.split()[13])
    r = Reindeer(speed, flytime, resttime)
    distance = r.race(2503)
    if distance > max_dist:
        max_dist = distance

# %%
print("Part 1: ", max_dist)
# %%
def race_with_points(time):
    reindeer_list = []
    for line in DATA:
        speed = int(line.split()[3])
        flytime = int(line.split()[6])
        resttime = int(line.split()[13])
        r = Reindeer(speed, flytime, resttime)
        reindeer_list.append(r)

    points = [0] * len(reindeer_list)
    for _ in range(time):
        distances = []
        for r in reindeer_list:
            r.__iterate__()
            distances.append(r.distance)
        max_distance = max(distances)
        for i, d in enumerate(distances):
            if d == max_distance:
                points[i] += 1
    return points

# %%
points = race_with_points(2503)
print("Part 2: ", max(points))
# %%
