class Node:
    def __init__(self,state,parent,action,cost,depth):
        self.state = state
        self.action = action
        self.parent = parent
        self.cost = cost
        self.depth = depth


    def expand(self,state,action, cost=1):
        return Node(state=state,parent=self,action=action,cost=cost+self.cost,depth=self.depth+1)

    def __repr__(self):
        return f'({self.state})'

    def path(self):

        path = []
        node = self

        while node.parent:
            path.append(node.action)
            node = node.parent

        return list(reversed(path))