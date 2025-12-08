import numpy as np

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
                dist = np.linalg.norm(np.array(c1) - np.array(c2))
                self.distances.append({"c1": c1, "c2": c2, "dist": dist})
        self.distances.sort(key=lambda c: c["dist"])

    def group_locations(self, max_iter):
        for d in range(max_iter):
            l = self.distances[d]
            c1 = l["c1"]
            c2 = l["c2"]
            new_group = {c1, c2}
            for i, group in enumerate(self.groups):
                if any([c == c1 or c == c2 for c in group]):
                    new_group.update(group)
                    del self.groups[i]
            self.groups.append(new_group)
        self.groups.sort(key=lambda c: len(c), reverse=True)

    def group_all_locations(self):
        d = 0
        while True:
            l = self.distances[d]
            c1 = l["c1"]
            c2 = l["c2"]
            new_group = {c1, c2}
            remove_ids = set()
            for i, group in enumerate(self.groups):
                if any([c == c1 or c == c2 for c in group]):
                    new_group.update(group)
                    remove_ids.add(i)
            self.groups.append(new_group)
            d += 1
            for j, i in enumerate(remove_ids):
                del self.groups[i-j]
            if max(len(group) for group in self.groups) == self.max_l:
                break
        print(c1, c2)
        return c1[0]*c2[0]

    def count_circuits(self):
        t = 1
        for group in self.groups[:3]:
            t *= len(group)
        return t



# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    j = JunctionBox("input_demo.txt")
    j.find_distances()
    j.group_locations(10)
    print(j.count_circuits())
    print(j.group_all_locations())


