def read_data(filename):
    with open(filename, 'r') as f:
        raw_data = f.read()
    data = raw_data.splitlines()
    return data

class Reactor:
    machines = {}
    distances = {}

    def __init__(self, filename):
        data = read_data(filename)
        for d in data:
            line = d.split()
            key = line[0][:3]
            items = set(line[1:])
            self.machines[key] = items
            self.machines["out"] = set()

    def get_dist(self, start, stop):
        if start == stop:
            return 1
        dist = (start, stop)
        if dist in self.distances:
            return self.distances[dist]
        s = sum([self.get_dist(m, stop) for m in self.machines[start]])
        self.distances[dist] = s
        return s

    def bfs(self, start, stop):
        state = start # "you"
        queue = [state] # ["you"]
        visited_states = {start: 1, stop: 0} # {"you": 1, "out": 0}
        while len(queue) > 0:
            q = queue.copy()
            for state in q:
                del queue[0]
                outputs = self.machines[state] # ['bbb', 'ccc']
                for next_state in outputs:
                    if next_state in visited_states:
                        visited_states[next_state] += visited_states[state]
                        # [queue.append(m) for m in self.machines[next_state]]
                        continue
                    queue.append(next_state)
                    visited_states[next_state] = visited_states[state]
        print(f"BFS: {start} -> {stop}:", visited_states[stop])
        return visited_states[stop]

    def count(self, start, stop):
        self.distances = {}
        t = self.get_dist(start, stop)
        self.bfs(start, stop)
        return t


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    r = Reactor("input_demo.txt")
    print(r.count("you", "out"))

    r = Reactor("input_demo_2.txt")
    print(r.count("svr", "out"))
    print(r.count("svr", "fft") * r.count("fft", "dac") * r.count("dac", "out") +
          r.count("svr", "dac") * r.count("dac", "fft") * r.count("fft", "out"))

    r = Reactor("input.txt")
    print(r.count("you", "out"))
    print(r.count("svr", "out"))
    print(r.count("svr", "fft") * r.count("fft", "dac") * r.count("dac", "out") +
          r.count("svr", "dac") * r.count("dac", "fft") * r.count("fft", "out"))
