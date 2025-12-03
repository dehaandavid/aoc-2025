def read_data(filename):
    with open(filename, 'r') as f:
        raw_data = f.read()
    data = raw_data.splitlines()
    return data

class Safe:
    position = 50
    zero_count_one = 0
    zero_count_two = 0

    def dial(self, line):
        direction = line[0]
        amount = int(line[1:])
        starts_at_zero = self.position == 0

        self.position += amount * (1 if direction == 'R' else -1)
        self.zero_count_one += self.position % 100 == 0
        self.zero_count_two += abs(self.position) // 100 + (not starts_at_zero and self.position <= 0)
        self.position %= 100


    def find_all_zeroes(self, data):
        for line in data:
            self.dial(line)
        return self.zero_count_one, self.zero_count_two


if __name__ == "__main__":
    d = read_data("input.txt")
    z = Safe().find_all_zeroes(d)
    print(z)
    # (1100, 6358)
