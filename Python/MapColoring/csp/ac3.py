class AC3:
    def __init__(self,csp):
        self.csp = csp
    #aggiungo tutti i vincoli a 2 in una lista
    def all_arcs(self):
        return [cons for cons in self.csp.constraints if cons.degree == 2]

    def add_neighbours(self,queue,arc):
        x_i,_ = arc.variables
        neighbours = [arc for arc in self.all_arcs() if arc.variables[1] == x_i]
        queue.extend(neighbours)


    def run(self,state):
        queue = self.all_arcs()

        while queue:

            # stop condition c'è almeno un variabile senza valori assegnabili
            if 0 in [len(v) for k,v in self.csp.domains.items()]:
                return False
            arc = queue.pop()

            if self.csp.removing_inconsistent_arcs(arc=arc,actual_state=state):
                self.add_neighbours(queue,arc)
        return True







