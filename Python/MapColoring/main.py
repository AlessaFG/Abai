from csp.problem import *
from csp.backtracking import *

problem = MapColoring
search = Backtracking(problem=problem,
                      var_criterion=degree_heuristic,
                      value_criterion=least_constraining_value)
initial_state = {}

print(search.run(initial_state))