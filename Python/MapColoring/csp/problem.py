from csp.constraints import *


class Csp:
    def __init__(self, variables, domains, constraints):
        self.initial_state = dict()
        self.variables = variables
        self.domains = domains
        self.constraints = constraints

    def consistent(self,state):
        return all([c.check(state) for c in self.constraints])

    def complete(self,state):
        return len(state) == len(self.variables)
    #ricordati che lo stato è un dizionario e len conta le chiavi

    def goal_test(self, state):
        return self.consistent(state) and self.complete(state)

    def assign(self,state,variable,value):
        if variable in self.variables and value in self.domains[variable]:
            new_state = dict(state)
            new_state[variable] = value
            return new_state
        raise ValueError

    def rollback(self,state,variable):
        if variable in self.variables: # {'Wa' :'red', 'NT' : green}
            new_state = dict(state) #{'Wa' :'red', 'NT' : green}
            del new_state[variable] #{'Wa' :'red')
            return new_state
        raise ValueError

    def legal_moves(self,state,variable):
        possible_assignments = self.domains[variable]
        return [assign for assign in possible_assignments
                if  self.consistent(self.assign(state,variable,assign))]


    def count_constraints(self,first_variable,second_variable):
        return sum([1 for c in self.constraints
                    if first_variable in c.variables
                    and second_variable in c.variables])

    def remaining_constraints(self,state, variable):
        remaining_variables = [var for var in self.variables if var not in state and var != variable]
        if remaining_variables:
            return sum([self.count_constraints(variable,rem_var) for rem_var in remaining_variables])
        return 0


    def assignable_variables(self,state):
        return [variable for variable in self.variables if variable not in state]

    def remove_inconsistent_value(self,arc,actual_state):

        x_i, x_j = arc.variables

        removed = False
        for value_i in self.domains[x_i]:

            state = self.assign(actual_state,x_i,value_i)

            assignments = [arc.check(self.assign(state,x_j,value_j)) for value_j in self.domains[x_j]]

            if not any(assignments):
                self.domains[x_j].remove(value_i)
                removed = True
        return False


map_vars = ['WA','NT','Q','NWS','V','SA','T']
map_domains = {var: ['green','red','blue'] for var in map_vars}
map_constraints = [DifferentValueConstraint(['WA','NT']),
                       DifferentValueConstraint(['WA','SA']),
                       DifferentValueConstraint(['SA','NT']),
                       DifferentValueConstraint(['SA','Q']),
                       DifferentValueConstraint(['SA','NSW']),
                       DifferentValueConstraint(['SA','V']),
                       DifferentValueConstraint(['Q','NT']),
                       DifferentValueConstraint(['NSW','Q']),
                       DifferentValueConstraint(['V','NSW']),
                       ]

MapColoring = Csp(variables=map_vars,domains=map_domains,constraints=map_constraints)






