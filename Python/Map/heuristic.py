import random


def random_variable(csp,assignment):
    unassigned_variables = [var for var in csp.variables if var not in assignment.keys()]
    return random.choice(unassigned_variables)

def unordered_variable(csp,assignment,variable):
    return csp.domains[variable]

def minimum_remaining_value(csp,assignment):
    unassigned_variables = [var for var in csp.variables if var not in assignment.keys()]
    return min(unassigned_variables,key=lambda var: len(csp.domains[var]))

def degree_heuristic(csp, assignment):
    unassigned = [var for var in csp.variables if var not in assignment.keys()]
    constraints_count = {v:0 for v in unassigned}

    for c in csp.constraints:
        if c.var1 in unassigned and c.var2 in unassigned:
            constraints_count[c.var1] += 1
            constraints_count[c.var2] += 1

    return max(unassigned, key = lambda v: constraints_count[v])

def least_value_constraint(csp,assignment,variable):
    def remove_value(variable,value):
        count = 0
        unassigned_variables = [var for var in csp.variables if var not in assignment.keys()]

        for var in unassigned_variables:
            count += sum(1 for var in csp.domains[var] if not csp.consistent({**assignment,variable:value,var:value}))
        return count
    return sorted(csp.domains[variable], key = lambda value: remove_value(variable,value))

