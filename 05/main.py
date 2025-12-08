def read_data(filename):
    with open(filename, 'r') as f:
        raw_data = f.read()
    data = raw_data.split("\n\n")
    return data


class Kitchen:
    lower_ids = []
    upper_ids = []
    ingredients = []
    fresh_ingredients = set()
    new_id_ranges = []

    def __init__(self, filename):
        data = read_data(filename)
        self.ingredients = [int(d) for d in data[1].split()]
        for r in data[0].split():
            sep = r.index('-')
            self.lower_ids.append(int(r[:sep]))
            self.upper_ids.append(int(r[sep + 1:]))


    def find_fresh_ingredients(self):
        for i in self.ingredients:
            for l, u in zip(self.lower_ids, self.upper_ids):
                if l <= i <= u:
                    self.fresh_ingredients.add(i)
                    break
        return len(self.fresh_ingredients)


    def find_fresh_id_ranges(self):
        for l, u in zip(self.lower_ids, self.upper_ids):
            new_range = [l, u]
            remove_ids = []
            for i, existing_range in enumerate(self.new_id_ranges):
                if min(l, existing_range[0]) == existing_range[0] and max(u, existing_range[1]) == existing_range[1]:
                    break
                if min(l, existing_range[0]) == l and min(u, existing_range[0]) == existing_range[0]:
                    new_range[1] = max(u, existing_range[1])
                    remove_ids.append(i)
                if max(u, existing_range[1]) == u and max(l, existing_range[1]) == existing_range[1]:
                    new_range[0] = min(l, existing_range[0])
                    if i not in remove_ids:
                        remove_ids.append(i)
            else:
                for j, i in enumerate(remove_ids):
                    del self.new_id_ranges[i-j]
                self.new_id_ranges.append(new_range)

    def find_total_fresh_ids(self):
        total = 0
        for r in self.new_id_ranges:
            total += r[1] - r[0] + 1
        return total


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    k = Kitchen("input.txt")
    print(k.find_fresh_ingredients())
    k.find_fresh_id_ranges()
    print(k.new_id_ranges)
    print(k.find_total_fresh_ids())


