def read_data(filename):
    with open(filename, 'r') as f:
        raw_data = f.read()
    data = raw_data.splitlines()
    return data


class Warehouse:
    # y, x
    paper = set()
    directions = {(-1, -1), (-1, 0), (-1, 1), (0, 1), (1, 1), (1, 0), (1, -1), (0, -1)}
    reachable = []

    def __init__(self, filename):
        data = read_data(filename)
        self.find_paper(data)

    def find_paper(self, data):
        for i, line in enumerate(data):
            for j, ch in enumerate(line):
                if ch == '@':
                    self.paper.add((i, j))

    def count_reachable_total(self):
        any_reachable = True
        while any_reachable:
            reachable = self.count_reachable()
            if reachable == 0:
                any_reachable = False
            self.reachable.append(reachable)

    def count_reachable(self):
        reachable = 0
        paper = self.paper.copy()
        for p in paper:
            adjacent = {tuple(map(sum, zip(direction, p))) for direction in self.directions}
            intersect = adjacent.intersection(paper)
            if len(intersect) < 4:
                self.paper.remove(p)
                reachable += 1
        return reachable


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    W = Warehouse("input.txt")
    W.count_reachable_total()
    print(W.reachable[0])
    print(sum(W.reachable))


