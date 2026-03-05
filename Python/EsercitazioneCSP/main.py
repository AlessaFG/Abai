from csp import CSP
from backtracking import Backtracking, BacktrackingWithFC
from heuristics import *
from ac3 import *

class DifferentValues:

    def __init__(self, var1,var2):
        self.var1 = var1
        self.var2 = var2

    def check(self, assignment):
        value1 = assignment.get(self.var1)
        value2 = assignment.get(self.var2)
        if value1 and value2:
            return value1 != value2
        return True
class FixedValue:
    def __init__(self, var, value):
        self.var = var
        self.value = value

    def check(self, assignment):
        if assignment.get(self.var):
            return assignment.get(self.var) == self.value
        return True



constraints = [
        DifferentValues('SA', 'WA'),
        DifferentValues('SA', 'NT'),
        DifferentValues('SA', 'Q'),
        DifferentValues('SA', 'NSW'),
        DifferentValues('SA', 'V'),
        DifferentValues('WA', 'NT'),
        DifferentValues('NT', 'Q'),
        DifferentValues('Q', 'NSW'),
        DifferentValues('NSW', 'V'),
        #FixedValue('SA', 'red'),
        #FixedValue('NT', 'green'),
        #FixedValue('T', 'blue'),
        #FixedValue('Q', 'blue'),
    ]




variables = ['WA', 'NT', 'Q', 'NSW', 'V', 'SA', 'T']
domain = ['red', 'green', 'blue']
domains = {variable: domain for variable in variables}

csp = CSP(variables, domains, constraints)

print(csp.assign({}, 'SA', 'green'))
print(csp.unassign({'SA': 'green'}, 'SA'))
print(csp.complete({'SA': 'green'}))
print(csp.consistent({'SA': 'green'}))
c = DifferentValues('SA', 'V')
print(c.check({'SA': 'green', 'V': 'green'}))
print(c.check({'SA': 'green'}))

search = BacktrackingWithFC(csp, variable_criterion=degree_heuristic, value_criterion=unordered_value)
print(search.run())

#print(csp.compute_neighbours())

ac3 = AC3(csp)
print(ac3.csp.domains)
ac3.run()
print(ac3.csp.domains)




