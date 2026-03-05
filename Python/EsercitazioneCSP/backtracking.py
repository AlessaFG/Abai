import copy


class Backtracking:
    def __init__(self,csp, variable_criterion, value_criterion):
        self.csp = csp
        self.variable_criterion = variable_criterion
        self.value_criterion = value_criterion

    def recursive_run(self, assignment):
        if self.csp.consistent(assignment) and self.csp.complete(assignment):
            return assignment

        variable = self.variable_criterion(self.csp, assignment)

        for value in self.value_criterion(self.csp, variable, assignment):
            self.csp.assign(assignment, variable, value)
            if self.csp.consistent(assignment):
                result = self.recursive_run(assignment)

                if result:
                    return result

            self.csp.unassign(assignment, variable)

        return False

    def run(self):
        return self.recursive_run({})


class BacktrackingWithFC:
    def __init__(self, csp, variable_criterion, value_criterion):
        self.csp = csp
        self.variable_criterion = variable_criterion
        self.value_criterion = value_criterion

    def forward_check(self, assignment, variable):
        new_domain = copy.deepcopy(self.csp.domains)

        for var in self.csp.variables:
            new_assignment = copy.deepcopy(assignment)
            if var not in new_assignment and var in self.csp.neighbours.get(variable, []):
                for value in new_domain[var][:]:
                    self.csp.assign(new_assignment, var, value)
                    if not self.csp.consistent(new_assignment):
                        new_domain[var] = [v for v in new_domain[var] if v != value]
                        print(f'New domain: {new_domain[var]}')

                if len(new_domain[var]) == 0:
                    print(f'Empty Domain of {var}')
                    return False
        return new_domain

    def recursive_backtracking(self, assignment):

        # Base case
        if self.csp.complete(assignment) and self.csp.consistent(assignment):
            return assignment

        variable = self.variable_criterion(self.csp, assignment)

        for value in self.value_criterion(self.csp, variable, assignment):
            self.csp.assign(assignment, variable, value)

            old_domains = copy.deepcopy(self.csp.domains)
            new_domains = self.forward_check(assignment, variable)

            if new_domains and self.csp.consistent(assignment):
                result = self.recursive_backtracking(assignment)

                if result:
                    return result

            self.csp.domains = old_domains
            self.csp.unassign(assignment, variable)

        return False

    def run(self):
        return self.recursive_backtracking({})








