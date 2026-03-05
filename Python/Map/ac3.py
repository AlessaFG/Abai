
class AC3:
    def __init__(self,csp):
        self.csp = csp
        self.queue = self.arcs()

    def arcs(self):
        queue = []
        for var in self.csp.neighbors.keys():
            queue += [(var,neigh) for neigh in self.csp.neighbors[var]]
        return queue

    def remove_inconsistent(self,var1,var2):
        removed = False
        for value1 in self.csp.domains[var1][:]:
            consistent_results = [self.csp.consistent({var1:value1,var2:value2}) for value2 in self.csp.domains[var2]]
            if not any(consistent_results):
                removed = True
                self.csp.domains[var1].remove(value1)
        return removed

    def run(self):
        while len(self.queue) > 0:
            var1,var2 = self.queue.pop(0)

            if self.remove_inconsistent(var1,var2):
                if len(self.csp.domains[var1]) ==0:
                    return False

                for var_n in self.csp.neighbors[var1]:
                    if var_n != var2:
                        self.queue.append((var_n,var1))
        return True

