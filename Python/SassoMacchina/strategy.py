class UniformSearch:
    def __init__(self):
        self.visited = set()

    def add_visited(self,state):
        self.visited.add(state)

    def select(self,fringe, new_nodes):
        fringe = fringe + new_nodes
        fringe = [n for n in fringe if n.state not in self.visited]
        return sorted(fringe, key=lambda n: -n.cost)