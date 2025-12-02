def read_data(filename):
    with open(filename, 'r') as f:
        raw_data = f.read()
    data = raw_data.split(',')
    return data

class ComputerIDs:
    data = []
    invalid_ids = []

    def process_data(self, data):
        self.data = []
        for rng in data:
            sep = rng.index('-')
            self.data.extend(range(int(rng[:sep]), int(rng[sep+1:])+1))

    def find_invalid_ids(self):
        for i in self.data:
            s = str(i)
            l = len(s)//2
            if s[:l] == s[l:]:
                self.invalid_ids.append(i)

    def find_invalid_ids_part_two(self):
        for i in self.data:
            s = str(i)
            for l in range(1, len(s)//2+1):
                if s[:l] * (len(s)//l) == s:
                    self.invalid_ids.append(i)
                    break

    def calculate_total(self):
        return sum(self.invalid_ids)


if __name__ == "__main__":
    d = read_data("input.txt")
    C = ComputerIDs()
    C.process_data(d)
    C.find_invalid_ids_part_two()
    print(C.calculate_total())
