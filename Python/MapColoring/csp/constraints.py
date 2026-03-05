class Constraints:
    def __init__(self,variables):
        self.variables = variables
        self.degree = len(variables)
    def check(self,state):
        return True

class UnitaryConstraint(Constraints):
    def __init__(self,variable):
        self.variable = variable
        super(UnitaryConstraint,self).__init__(variables=variable)

    def check(self,state):
        return True

class ValueConstraint(UnitaryConstraint):
    def __init__(self,variable,accepted_values):
        super(ValueConstraint,self).__init__(variable=variable)
        self.accepted_values = accepted_values
    def check(self,state):
        if self.variable in state:
            return state[self.variable] in self.accepted_values
        return True

class DifferentValueConstraint(UnitaryConstraint):
    def check(self,state):
        values = [state[var] for var in self.variables if var in state]
        return len(values) == len(set(values))


