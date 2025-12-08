def read_data(filename):
    with open(filename, 'r') as f:
        raw_data = f.read()
    data = raw_data.splitlines()
    return data

class Tacyon:
    # y, x
    splitters = []
    current_beams = {}

    def __init__(self, filename):
        data = read_data(filename)
        self.l = len(data)
        self.current_beams[data[0].find("S")] = 1
        self.find_splitters(data)

    def find_splitters(self, data):
        for i, line in enumerate(data):
            for j, ch in enumerate(line):
                if ch == "^":
                    self.splitters.append([i, j])

    def generate_next_beams(self, y, s):
        next_beams = {}
        for [x, value] in self.current_beams.items():
            next_coordinate = [y+1, x]
            if next_coordinate in self.splitters:
                next_beams[x-1] = value + (next_beams[x-1] if x-1 in next_beams else 0)
                next_beams[x+1] = value + (next_beams[x+1] if x+1 in next_beams else 0)
                s += 1
            else:
                next_beams[x] = value + (next_beams[x] if x in next_beams else 0)
        return next_beams, s

    def find_total_beam_value(self):
        s = 0
        for y in range(self.l):
            self.current_beams, s = self.generate_next_beams(y, s)
        print(sum(self.current_beams.values()))
        return s


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    t = Tacyon("input.txt")
    print(t.find_total_beam_value())


