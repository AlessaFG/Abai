from csp import CSP
from ac3 import AC3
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
#ac3.remove_inconsistent_value('X', 'Y')
#ac3.remove_inconsistent_value('Y', 'X')
print(ac3.csp.domains)