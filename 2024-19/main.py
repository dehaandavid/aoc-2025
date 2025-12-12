def read_data(filename):
    with open(filename, 'r') as f:
        raw_data = f.read()
    data = raw_data.split("\n\n")
    return data

class Towels:
    towels = []
    designs = []

    def __init__(self, filename):
        data = read_data(filename)
        self.towels = data[0].split(", ")
        self.designs = data[1].splitlines()
        self.possible_designs = {}
        for towel in self.towels:
            self.design_is_possible(towel)

    def design_is_possible(self, design: str):
        if design in self.possible_designs:
            return self.possible_designs[design]
        n = 0
        for towel in self.towels:
            l = len(towel)
            if design[:l] == towel:
                if design == towel:
                    n += 1
                else:
                    n += self.design_is_possible(design[l:])
        self.possible_designs[design] = n
        return n


    def find_possible_designs(self):
        total_1 = 0
        total_2 = 0
        for design in self.designs:
            value = self.design_is_possible(design)
            total_1 += 1 if value > 0 else 0
            total_2 += value
        return total_1, total_2


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    t = Towels("input.txt")
    print(t.find_possible_designs())


