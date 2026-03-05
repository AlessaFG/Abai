from node import Node

class TreeSearch:

    def __init__(self,problem, strategy):
        self.problem = problem
        self.strategy = strategy
        self.fringe = []


    def run(self):

        node = Node(state=self.problem.initial_state,parent=None,action=None,cost=0, depth=0)

        while True:
            if self.problem.goal_test(node.state):
                return 'Il percorso deve essere attraversato cosi', node

            self.strategy.add_visited(node.state)

            new_states = self.problem.successors(node.state)

            new_nodes = [node.expand(state=s,action=a,cost=self.problem.cost(node.state,a)) for s,a in new_states]

            self.fringe = self.strategy.select(self.fringe,new_nodes)

            if len(self.fringe) == 0:
                return 'Stop', []

            node = self.fringe.pop()


