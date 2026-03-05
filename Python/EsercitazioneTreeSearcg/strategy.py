class BreadthFirstSearch:
    def add_visited(self,state):
        pass

    def select(self,fringe,new_nodes):
        return new_nodes + fringe


class DeepFirstSearch:
    def add_visited(self,state):
        pass
    def select(self,fringe,new_nodes):
        return fringe + new_nodes

class GraphDepthFirstSearch:
    def __init__(self):
        self.visited = set()

    def add_visited(self, state):
        self.visited.add(state)

    def select(self,fringe,new_nodes):
        fringe = fringe + new_nodes
        return [n for n in fringe if n.state not in self.visited]

class DepthLimitedSearch:
    def __init__(self, limit):
        self.limit = limit
    def add_visited(self,state):
        pass
    def select(self,fringe,new_nodes):
        fringe = fringe + new_nodes
        return [n for n in fringe if n.depth <= self.limit]

class DepthIterativeSearch:
    def __init__(self):
        self.limit = 1
        pass
    def add_visited(self,state):
        pass
    def select(self,fringe,new_nodes):

        if self.limit < 10:
            fringe = fringe + new_nodes
            fringe = [n for n in fringe if n.depth <= self.limit]
            self.limit += 1
        return fringe

class UniformCostSearch:
    def __init__(self):
        self.visited = set()

    def add_visited(self,state):
        self.visited.add(state)

    def select(self,fringe,new_nodes):
        fringe = new_nodes + fringe
        fringe = [n for n in fringe if n.state not in self.visited]
        return sorted(fringe, key=lambda n: -n.cost)

class GreedySearch:
    def __init__(self, problem):
        self.visited = set()
        self.problem = problem
    def add_visited(self,state):
        self.visited.add(state)

    def select(self,fringe,new_nodes):
        fringe = new_nodes + fringe
        fringe = [n for n in fringe if n.state not in self.visited]
        return sorted(fringe, key=lambda n: -self.problem.h(n.state))

class Astar:
    def __init__(self,problem):
        self.problem = problem
        self.visited = set()

    def add_visited(self,state):
        self.visited.add(state)

    def select(self,fringe,new_nodes):
        fringe = new_nodes + fringe
        fringe = [n for n in fringe if n.state not in self.visited]
        return sorted(fringe, key=lambda n: -(self.problem.h(n.state)+n.cost))







