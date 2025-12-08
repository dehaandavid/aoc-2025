def read_data(filename):
    with open(filename, 'r') as f:
        raw_data = f.read()
    data = raw_data.splitlines()
    return data


class Math:
    data, ops = [], []

    def __init__(self, filename):
        self.data = read_data(filename)
        self.ops = self.data[-1].split()

    def calculate_total_sum(self):
        total = 0
        numbers = []
        for i in range(len(self.data)-1):
            numbers.append(self.data[i].split())
        for i, op in enumerate(self.ops):
            if op == "+":
                total += sum(int(n[i]) for n in numbers)
            else:
                t = 1
                for n in numbers:
                    t *= int(n[i])
                total += t
        return total

    def calculate_total_sum_vertically(self):
        numbers = []
        l = len(self.data[0])
        for i in range(l):
            num = ""
            for d in self.data[:-1]:
                num += d[i]
            numbers.append(num)
        numbers.append("   ")

        # print(numbers)
        total = 0
        i = 0
        for op in self.ops:
            t = 0 if op == "+" else 1
            c = True
            while c:
                n = numbers[i]
                if n.strip() == "":
                    c = False
                    i += 1
                    continue
                else:
                    n = int(n)
                if op == "+":
                    t += n
                else:
                    t *= n
                i += 1
            total += t

        return total


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    m = Math("input.txt")
    print(m.calculate_total_sum())
    print(m.calculate_total_sum_vertically())


