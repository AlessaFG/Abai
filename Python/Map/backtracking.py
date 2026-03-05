
class Backtracking:
    def __init__(self,csp, variable_criterion, value_criterion):
        self.variable_criterion = variable_criterion
        self.value_criterion = value_criterion
        self.csp = csp

    def recursive_run(self,assignment):
        if self.csp.consistent(assignment) and self.csp.complete(assignment):
            return assignment

        variable = self.variable_criterion(self.csp,assignment)
        for value in self.value_criterion(self.csp,assignment, variable):
            self.csp.assign(assignment,variable,value)
            if self.csp.consistent(assignment):
                result = self.recursive_run(assignment)

                if result:
                    return result

            self.csp.unassign(assignment,variable)

        return False

    def run(self):
        return self.recursive_run({})