class CSP:
    def __init__(self,variables, domains, constraints):
        self.variables = variables
        self.domains = domains
        self.constraints = constraints
        self.neighbors = self.compute_neighbors()

    def assign(self,assignment,variable,value):
        assignment[variable] = value
        return assignment

    def unassign(self,assignment,variable):
        return assignment.pop(variable)

    def complete(self,assignment):
        return len(assignment) == len(self.variables)

    def consistent(self,assignment):
        return all([c.check(assignment) for c in self.constraints])

    def compute_neighbors(self):
        neighbors = {}
        for c in self.constraints:
            neighbors.setdefault(c.var1,[]).append(c.var2)
            neighbors.setdefault(c.var2, []).append(c.var1)
        return neighbors