def read_data(filename):
    with open(filename, 'r') as f:
        raw_data = f.read()
    data = raw_data.splitlines()
    return data

class Race:
    # y, x
    walls = []
    paths = []
    route = {}
    shortcuts = {}
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    shortcut_directions = [(-2, 0), (2, 0), (0, -2), (0, 2)]

    def __init__(self, filename):
        data = read_data(filename)
        for i, line in enumerate(data):
            for j, ch in enumerate(line):
                if ch == "S":
                    self.paths.append((i, j))
                    self.start = (i, j)
                if ch == "E":
                    self.paths.append((i, j))
                    self.end = (i, j)
                if ch == "#":
                    self.walls.append((i, j))
                if ch == ".":
                    self.paths.append((i, j))


    def find_route(self):
        explored = []
        loc = self.end
        value = 0
        while True:
            explored.append(loc)
            self.route[loc] = value
            if loc == self.start:
                break
            for next_loc in [tuple(map(sum, zip(direction, loc))) for direction in self.directions]:
                if next_loc in self.paths and next_loc not in explored:
                    loc = next_loc
                    break
            value += 1

    def find_shortcuts_with_length(self, length):
        directions = []
        for i in range(-length, length + 1):
            for j in range(-length, length + 1):
                if 2 <= abs(i) + abs(j) <= length:
                    directions.append((i, j))
        for loc in self.route:
            for direction in directions:
                dest = tuple(map(sum, zip(direction, loc)))
                if dest in self.route and self.route[dest] < self.route[loc] - sum(direction):
                    if loc in self.shortcuts:
                        self.shortcuts[loc][dest] = self.route[loc] - self.route[dest] - sum(direction)
                    else:
                        self.shortcuts[loc] = {dest: self.route[loc] - self.route[dest] - sum(direction)}
        for s in self.shortcuts:
            print(self.shortcuts[self.start])

    def find_shortcuts(self):
        for loc in self.route:
            possible_wall = [tuple(map(sum, zip(direction, loc))) for direction in self.directions]
            possible_route = [tuple(map(sum, zip(direction, loc))) for direction in self.shortcut_directions]
            for wall, route in zip(possible_wall, possible_route):
                if wall in self.walls and route in self.route:
                    self.shortcuts[wall] = self.route[loc] - self.route[route] - 2
        # print(self.shortcuts)

    def best_shortcuts(self, n):
        t = 0
        for d in self.shortcuts.values():
            t += len([1 for num in d.values() if num >= n])
        return t


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    r = Race("input_demo.txt")
    r.find_route()
    # r.find_shortcuts()
    r.find_shortcuts_with_length(10)
    print(r.best_shortcuts(72))


