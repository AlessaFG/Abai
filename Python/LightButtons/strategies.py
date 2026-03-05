class BreadthFirstSearch:
    def __init__(self):
        self.visited = []

    def add_visited(self,state):
        self.visited.append(state)

    def select(self,fringe, new_nodes):
        fringe = new_nodes + fringe
        return [n for n in fringe if n.state not in self.visited]
