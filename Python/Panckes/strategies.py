class BreadthFirstSearch:
    def __init__(self):
        self.visited = set()

    def add_visited(self,state):
        self.visited.add(state)

    def select(self,fringe, new_nodes):
        return new_nodes + fringe

