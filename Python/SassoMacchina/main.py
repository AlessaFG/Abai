import strategy
from problem import Problem
from search import *
from strategy import *


initial_state = (
    0, 0, 1, 0, 0,
    0, 0, 0, 0, 0,
    0, 0, 0, 0, 0,
    0, 0, 0, 0, 0,
    0, 0, 0, 0, 0
)



problem = Problem(initial_state)
print(problem.get_position_car(initial_state))
print(problem.action(initial_state))
print(problem.result(initial_state,'Down'))
print(problem.successors(initial_state))

print('======================')
strategy = UniformSearch()
search = TreeSearch(problem=problem,strategy=strategy)



result, node =search.run()
print(result)
print(node.path())
