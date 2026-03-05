class BreadthFirstSearch:
    def __init__(self):
    def add_visited(self):
        pass
    def select(self,fringe,new_nodes):
        return new_nodes + fringe

class DepthFirstSearch:
    def add_visited(self):
        pass
    def select(self,fringe,new_nodes):
        return fringe + new_nodes

class GraphBreadthFirstSearch:
    def __init__(self):
        self.visited = set()

    def add_visited(self,state):
        self.visited.add(state)
    def select(self,fringe,new_nodes):
        fringe = fringe + new_nodes
        return [n for n in fringe if n.state not in self.visited]
class DeepLimited:
    def __init__(self,limit):
        self.visited = set()
        self.limit = limit

    def add_visited(self,state):
        self.visited.add(state)

    def select(self,fringe,new_nodes):
        fringe = fringe + new_nodes
        fringe = [n for n in fringe if n.state not in self.visited and n.depth <= self.limit]
        return fringe

class UniformCost:
    def __init__(self):
        self.visited = set()
    def add_visited(self,state):
        self.visited.add(state)
    def select(self,fringe,new_nodes):
        fringe = fringe + new_nodes
        fringe = [n for n in fringe if n.state not in self.visited]
        return sorted(fringe,key=lambda n: -n.cost)
class Greedy:
    def __init__(self, problem):
        self.visited = set()
        self.problem = problem
    def add_visited(self,state):
        self.visited.add(state)

    def select(self,fringe,new_nodes):
        fringe = fringe + new_nodes
        fringe = [n for n in fringe if n.state not in self.visited]
        return sorted(fringe,key=lambda n: -self.problem.h(n.state))
class Astar:
    def __init__(self, problem):
        self.visited = set()
        self.problem = problem
    def add_visited(self,state):
        self.visited.add(state)

    def select(self,fringe,new_nodes):
        fringe = fringe + new_nodes
        fringe = [n for n in fringe if n.state not in self.visited]
        return sorted(fringe,key=lambda n: -(self.problem.h(n.state)+n.cost))

