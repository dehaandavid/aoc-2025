def read_data(filename):
    with open(filename, 'r') as f:
        raw_data = f.read()
    data = raw_data.splitlines()
    return data

class Escalator:
    banks = []
    m = ["9", "8", "7", "6", "5", "4", "3", "2", "1"]

    def __init__(self, data):
        self.banks = data

    def find_max_jolts(self, digits):
        max_jolts = []
        for b in self.banks:
            start = 0
            max_jolt = ""
            for i in range(digits):
                for m in self.m:
                    j = b.find(m, start, len(b)-digits+i+1)
                    if j > -1:
                        start = j+1
                        max_jolt += m
                        break
            max_jolts.append(int(max_jolt))
        return sum(max_jolts)


if __name__ == "__main__":
    d = read_data("input.txt")
    E = Escalator(d)
    print(E.find_max_jolts(2))
    print(E.find_max_jolts(12))
