import numpy as np

def read_data(filename):
    with open(filename, 'r') as f:
        raw_data = f.read()
    data = raw_data.split("\n\n")
    return data

class Presents:
    # y, x
    presents = []
    regions = []
    quantities = []

    def __init__(self, filename):
        data = read_data(filename)
        self.data = [d.splitlines() for d in data]

    def parse_data(self):
        for data in self.data[:-1]:
            present = np.zeros((3, 3))
            for i, line in enumerate(data[1:]):
                for j, ch in enumerate(line):
                    if ch == "#":
                        present[i][j] = 1
            self.presents.append(present)

        for line in self.data[-1]:
            d = line.split()
            x = d[0].find("x")
            self.regions.append((int(d[0][:x]), int(d[0][x+1:-1])))
            self.quantities.append([int(n) for n in d[1:]])

    def illegal_calculations(self):
        total = 0
        for r, quantities in zip(self.regions, self.quantities):
            map_size = r[0]*r[1]
            q_size = 0
            for q, present in zip(quantities, self.presents):
                print(q, np.sum(present), q*np.sum(present), r, map_size)
                q_size += q*np.sum(present)
            if q_size < map_size:
                total += 1
        return total


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    p = Presents("input.txt")
    p.parse_data()
    print(p.illegal_calculations())

