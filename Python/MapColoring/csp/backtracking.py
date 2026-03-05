def minimum_remaining_values(problem,state):

    return min(problem.assignable_variables(state), key=lambda var: len(problem.legal_moves(state,var)))

def degree_heuristic(problem,state):
    return max(problem.assignable_variables(state), key=lambda var: problem.remaining_constraints(state,var))

def least_constraining_value(problem,state,variable):

    assignable_values = problem.domains[variable]

    return  sorted(assignable_values, key=lambda v: -sum([len(problem.legal_moves(problem.assign(state,variable,v),var))
                                                          for var in problem.assignable_variables(problem.assign(state,variable,v))]))


class Backtracking:
    def __init__(self, problem, var_criterion, value_criterion):
        self.problem = problem
        self.var_criterion = var_criterion
        self.value_criterion = value_criterion

    def run(self,state):

        if self.problem.goal_test(state):
            return state

        variable = self.var_criterion(self.problem,state)

        if variable is None:
            return False

        values = self.value_criterion(self.problem,state, variable)

        if values is None:
            return False

        for value in values:

            new_state = self.problem.assign(state=state,variable=variable,value=value)

            if self.problem.consistent(new_state):
                state = dict(new_state)

                result = self.run(dict(state))

                if result:
                    return result
                else:
                    state = self.problem.rollback(state,variable)

        return False

    def forward_checking(self, state,domains):
        new_domains = dict(domains)
        for var in self.problem.variables:
            new_domains[var] = self.problem.legal_moves(state,var)
        return new_domains

    def run_with_forward_checking(self,state,domains):

        if self.problem.goal_test(state):
            return state

        if [] in domains.values():
            return False

        variable = self.var_criterion(self.problem,state)
        if variable is None:
            return False
        values = self.value_criterion(self.problem,state, variable)
        if values is None:
            return False

        for value in values:

            new_state = self.problem.assign(state=state,variable=variable,value=value)

            if self.problem.consistent(new_state):
                state = dict(new_state)

                new_domains = self.forward_checking(state,domains)
                del new_domains[variable]

                result = self.run_with_forward_checking(dict(state),new_domains)

                if result:
                    return result
                else:
                    state = self.problem.rollback(state,variable)
        return False



