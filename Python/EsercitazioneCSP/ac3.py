class AC3:
    def __init__(self, csp):
        self.csp = csp
        self.queue = self.arcs()

    def arcs(self):
        arcs = []
        for var in self.csp.neighbours.keys():
            arcs += [(var, neighbours) for neighbours in self.csp.neighbours[var]]
        return arcs


    def remove_inconsistent_value(self, x_i, x_j):
        removed = False
        # il [:] serve per creare una cosa
        for v_i in self.csp.domains[x_i][:]:
            constraints_results = [self.csp.consistent({x_i: v_i, x_j: v_j}) for v_j in self.csp.domains[x_j]]
            if not any(constraints_results):
                removed = True
                self.csp.domains[x_i].remove(v_i)
        return removed

    def run(self):
        while self.queue:
            x_i, x_j = self.queue.pop(0)
            if self.remove_inconsistent_value(x_i, x_j):
                if len(self.csp.domains[x_i]) ==0:
                    return False
                for x_k in self.csp.neighbours[x_i]:
                    self.queue += [(x_k, x_i)]
        return True









