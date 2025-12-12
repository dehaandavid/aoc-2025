def read_data(filename):
    with open(filename, 'r') as f:
        raw_data = f.read()
    data = raw_data.splitlines()
    return data

def find_area(p, q):
    a = 1
    for i, j in zip(p, q):
        a *= (abs(i - j) + 1)
    return a

class Floor:
    # x, y
    green_tiles = []
    border = set()

    def __init__(self, filename):
        data = read_data(filename)
        self.red_tiles = []
        for d in data:
            x, y = [int(n) for n in d.split(",")]
            self.red_tiles.append((x, y))
            self.border.add((x, y))
        self.avg_x = int(sum([x for x, y in self.red_tiles])/len(self.red_tiles))
        self.avg_y = int(sum([y for x, y in self.red_tiles])/len(self.red_tiles))

    def find_largest_area(self):
        m = 0
        for i, p in enumerate(self.red_tiles):
            for q in self.red_tiles[i+1:]:
                a = find_area(p, q)
                m = (a if a > m else m)
        return m

    def find_green_tiles(self):
        # edges:
        for i, a in enumerate(self.red_tiles):
            b = self.red_tiles[i-1]
            if a[0] == b[0]:
                # print(a[1] > b[1], list(range(a[1], b[1], -1 if a[1] > b[1] else 1)))
                [self.green_tiles.append((a[0], y)) for y in range(a[1], b[1], -1 if a[1] > b[1] else 1)]
            else:
                # print(a[0] > b[0], list(range(a[0], b[0], -1 if a[0] > b[0] else 1)))
                [self.green_tiles.append((x, a[1])) for x in range(a[0], b[0], -1 if a[0] > b[0] else 1)]
        self.border.update(self.green_tiles)

    def is_enclosed(self, x, y):
        if (x, y) in self.border:
            return True
        crosses = 0
        current_tile = False
        print()
        for i in range(0, x):
            if (i, y) in self.border and current_tile == False:
                crosses += 1
                current_tile = True
            if (i, y) not in self.border and current_tile == True:
                current_tile = False
        return crosses % 2 == 1

    def area_is_enclosed(self, p, q):
        # print("checking:", p, q)
        for x in range(p[0], q[0], -1 if p[0] > q[0] else 1):
            if not self.is_enclosed(x, p[1]):
                # print(p, q, (x, p[1]))
                return False
            if not self.is_enclosed(x, q[1]):
                # print(p, q, (x, q[1]))
                return False
        for y in range(p[1], q[1], -1 if p[1] > q[1] else 1):
            if not self.is_enclosed(p[0], y):
                # print(p, q, (p[0], y))
                return False
            if not self.is_enclosed(q[0], y):
                # print(p, q, (q[0], y))
                return False
        return True

    def inner_area_is_enclosed(self, p, q):
        if p[0] == q[0] or p[1] == q[1]:
            return False
        min_x = min(p[0], q[0]) + 1
        min_y = min(p[1], q[1]) + 1
        max_x = max(p[0], q[0]) - 1
        max_y = max(p[1], q[1]) - 1
        if any([(x, min_y) in self.border or (x, max_y) in self.border for x in range(min_x, max_x + 1)]):
            return False
        if any([(min_x, y) in self.border or (max_x, y) in self.border for y in range(min_y, max_y + 1)]):
            return False
        return True

    def find_largest_enclosed_area(self):
        m = 0
        l = len(self.red_tiles)
        for i, p in enumerate(self.red_tiles):
            print("Progress:", (i*(l-1)-i*(i-1)/2)/((l-1)*l/2))
            for j, q in enumerate(self.red_tiles[i+1:]):
                # print("Progress:", (l*i+j)/(l**2))
                a = find_area(p, q)
                if a < m:
                    continue
                if self.inner_area_is_enclosed(p, q):
                    m = a
        return m

    # USE ONLY FOR DEMO!
    def flood(self, x, y):
        if (x, y) in self.green_tiles:
            return
        self.green_tiles.append((x, y))
        self.flood(x - 1, y)
        self.flood(x, y - 1)
        self.flood(x + 1, y)
        self.flood(x, y + 1)

    def draw_map(self):
        max_x = max([x for x, y in self.red_tiles])
        max_y = max([y for x, y in self.red_tiles])
        self.flood(self.avg_x, self.avg_y)

        s = " 01234567890123\n"
        for y in range(max_y+3):
            s += str(y)[-1]
            for x in range(max_x+3):
                if (x, y) in self.red_tiles:
                    s += "#"
                elif (x, y) in self.green_tiles:
                    s += "X"
                else:
                    s += "."
            s += "\n"
        print(s)



# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    f = Floor("input_demo.txt")
    print(f.find_largest_area())
    f.find_green_tiles()
    # print(f.flood(f.avg_x, f.avg_y))
    # print("Map flooded")
    print(f.find_largest_enclosed_area())
    f.draw_map()
