import random

def random_variables(csp, assignment):
    return random.choice([var for var in csp.variables if var not in assignment.keys()])

def unordered_value(csp, variable, assigment):
    return csp.domains[variable]

def minimum_remaing_value(csp, assignment):
    unassigned_variables = [var for var in csp.variables if var not in assignment.keys()]
    return min(unassigned_variables, key=lambda var: len(csp.domains[var]))


def degree_heuristic(csp, assignment):
    unassigned_variables = [var for var in csp.variables if var not in assignment.keys()]
    count_constraints = {var : 0 for var in unassigned_variables}
    for c in csp.constraints:
        if c.var1 in unassigned_variables and c.var2 in unassigned_variables:
            count_constraints[c.var1] += 1
            count_constraints[c.var2] += 1

    return max(unassigned_variables, key=lambda var: count_constraints[var])


def least_constrained_value(csp,variable, assignment):
    def removed_value(variable,value):
        count = 0
        unassigned_variables = [var for var in csp.variables if var not in assignment.keys()]

        for var in unassigned_variables:
            count += sum(1 for val in csp.domains[var] if not csp.constraints({**assignment, variable: value, var: val}))
        return count
    order = sorted(csp.domains[variable], key=lambda value: removed_value(variable, value))
    return order









