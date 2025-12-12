from scipy.optimize import linprog, milp, LinearConstraint
import numpy as np

def read_data(filename):
    with open(filename, 'r') as f:
        raw_data = f.read()
    data = raw_data.splitlines()
    return data

def xor(it):
    return it[0] ^ it[1]

class Factory:
    diagrams = []
    schematics = []
    joltages = []

    def __init__(self, filename):
        data = read_data(filename)
        self.data = [d.split() for d in data]

    def parse_data(self):
        for line in self.data:
            diagram = []
            for ch in line[0]:
                if ch == ".":
                    diagram.append(0)
                if ch == "#":
                    diagram.append(1)
            self.diagrams.append(tuple(diagram))

        for i, diagram in enumerate(self.diagrams):
            schematics = []
            for button in self.data[i][1:-1]:
                schematic = [0]*len(diagram)
                button = button.replace("(", "").replace(",", "").replace(")", "")
                for n in button:
                    schematic[int(n)] = 1
                schematics.append(schematic)
            self.schematics.append(schematics)

        for line in self.data:
            joltage = [int(n) for n in line[-1][1:-1].split(",")]
            self.joltages.append(joltage)


    def bfs(self, diagram, schematics):
        schematics = [tuple(schematic) for schematic in schematics]
        state = tuple([0]*len(diagram))
        queue = [state]
        visited_states = [state]
        value = 0
        while True:
            if any(s == diagram for s in queue):
                return value
            q = queue.copy()
            for state in q:
                del queue[0]
                for schematic in schematics:
                    next_state = tuple([x%2 for x in map(sum, zip(state, schematic))])
                    if next_state not in visited_states:
                        queue.append(next_state)
                        visited_states.append(next_state)
            value += 1

    def milp(self, diagram, schematics):
        obj = [1]*len(schematics) + [0]*len(diagram)
        for i in range(len(diagram)):
            b = [0]*len(diagram)
            b[i] = -2
            schematics.append(b)
        lhs_eq = np.transpose(schematics)
        rhs_eq = np.array(diagram)
        linear_constraint = LinearConstraint(lhs_eq, rhs_eq, rhs_eq)
        opt = milp(c=obj, constraints=linear_constraint, integrality=1)
        # opt = linprog(c=obj, A_eq=lhs_eq, b_eq=rhs_eq, bounds=(0, None), method="highs", integrality=1)
        return round(opt["fun"])

    def milp_two(self, joltage, schematics):
        obj = [1]*len(schematics)
        lhs_eq = np.transpose(schematics)
        rhs_eq = np.array(joltage)
        linear_constraint = LinearConstraint(lhs_eq, rhs_eq, rhs_eq)
        opt = milp(c=obj, constraints=linear_constraint, integrality=1)
        # opt = linprog(c=obj, A_eq=lhs_eq, b_eq=rhs_eq, bounds=(0, None), method="highs", integrality=1)
        return round(opt["fun"])

    def find_fewest_total_presses(self):
        t = 0
        for diagram, schematics in zip(self.diagrams, self.schematics):
            t += self.bfs(diagram, schematics)
        return t

    def find_minimal_joltages(self):
        t = 0
        for joltage, schematics in zip(self.joltages, self.schematics):
            t += self.milp_two(joltage, schematics)
        return t


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    f = Factory("input.txt")
    f.parse_data()
    print(f.find_fewest_total_presses())
    print(f.find_minimal_joltages())
