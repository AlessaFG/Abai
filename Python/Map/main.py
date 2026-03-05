from csp import CSP
from constraints import DifferentValue, FixedValue, SumColors
from backtracking import Backtracking
from heuristic import *
from ac3 import AC3
variables = ['WA', 'NT', 'Q', 'NSW', 'V', 'SA', 'T']
domains = { var : ['red','green','blue'] for var in variables }

constraints = [DifferentValue('SA','WA'),
               DifferentValue('SA','NT'),
               DifferentValue('SA','Q'),
               DifferentValue('SA','NSW'),
               DifferentValue('SA','V'),
               DifferentValue('WA','NT'),
               DifferentValue('NT','Q'),
               DifferentValue('Q','NSW'),
               DifferentValue('NSW','V'),

               ]

csp = CSP(variables, domains, constraints)


search = Backtracking(csp=csp, variable_criterion=degree_heuristic, value_criterion=least_value_constraint)
print(search.run())

print(degree_heuristic(csp,{}))

class SquareValue:
    def __init__(self, var1, var2):
        self.var1 = var1
        self.var2 = var2

    def check(self, assignment):
        if self.var1 in assignment and self.var2 in assignment:
            val1 = assignment.get(self.var1)
            val2 = assignment.get(self.var2)
            return val1 == (val2 ** 2)
        return True

csp = CSP(['X', 'Y'], {'X': [i for i in range(10)], 'Y': [i for i in range(10)]}, [SquareValue('Y','X')])
ac3 = AC3(csp)
print(ac3.csp.domains)
ac3.run()
ac3.remove_inconsistent('X', 'Y')
ac3.remove_inconsistent('Y', 'X')
print(ac3.csp.domains)


