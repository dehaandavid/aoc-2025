def read_data(filename):
    with open(filename, 'r') as f:
        raw_data = f.read()
    data = raw_data.splitlines()
    return data

class JunctionBox:
    # x, y, z
    locations = []
    distances = []
    groups = []

    def __init__(self, filename):
        data = read_data(filename)
        locations = []
        for c in data:
            x, y, z = [int(n) for n in c.split(",")]
            locations.append((x,y,z))
        self.locations = locations
        self.max_l = len(data)

    def find_distances(self):
        for i, c1 in enumerate(self.locations):
            for c2 in self.locations[i+1:]:
                dist = ((c1[0]-c2[0])**2 + (c1[1]-c2[1])**2 + (c1[2]-c2[2])**2) ** 0.5
                self.distances.append({"c1": c1, "c2": c2, "dist": dist})
        self.distances.sort(key=lambda c: c["dist"])

    def group_locations(self, max_iter):
        for d in range(max_iter):
            l = self.distances[d]
            c1 = l["c1"]
            c2 = l["c2"]
            new_group = {c1, c2}
            remove_ids = []
            for i, group in enumerate(self.groups):
                if any([c == c1 or c == c2 for c in group]):
                    new_group.update(group)
                    remove_ids.append(i)
            for i in remove_ids[::-1]:
                # print(d, i, [c1, c2], new_group)
                del self.groups[i]
            self.groups.append(new_group)
        self.groups.sort(key=lambda c: len(c), reverse=True)

    def group_locations_inf(self):
        d = 0
        while True:
            l = self.distances[d]
            c1 = l["c1"]
            c2 = l["c2"]
            new_group = {c1, c2}
            remove_ids = []
            for i, group in enumerate(self.groups):
                if any([c == c1 or c == c2 for c in group]):
                    new_group.update(group)
                    remove_ids.append(i)
            for i in remove_ids[::-1]:
                # print(d, i, [c1, c2], new_group)
                del self.groups[i]
            self.groups.append(new_group)
            d += 1
            # print(c1, c2, [len(group) for group in self.groups], self.groups)
            if max(len(group) for group in self.groups) == self.max_l:
                break
        # print(c1, c2, [len(group) for group in self.groups], self.groups)
        return c1[0]*c2[0]

    def count_circuits(self):
        t = 1
        for group in self.groups[:3]:
            t *= len(group)
        return t



# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    j = JunctionBox("input.txt")
    j.find_distances()
    j.group_locations(1000)
    print(j.count_circuits())
    print(j.group_locations_inf())


