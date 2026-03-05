class Astar:
    def __init__(self,problem):
        self.visited = set()
        self.problem = problem

    def add_visited(self, state):
        self.visited.add(self.freeze_state(state))

    def freeze_state(self, state):
        left, right, torch = state
        return tuple(left), tuple(right), torch

    def select(self, fringe, new_nodes):
        fringe = fringe + new_nodes
        # prendi solo i nodi non visitati
        fringe = [n for n in fringe if self.freeze_state(n.state) not in self.visited]
        return sorted(fringe, key=lambda n: -(n.cost+self.problem.heuristic(n.state)))  # ordinamento crescente
