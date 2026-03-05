from src.problem import Problem
from src.strategy import *
from src.search import *
import random



initial_state = (2,1,3,4,5,6,7,8,0)

problem = Problem(initial_state=initial_state)
print(problem.h(initial_state))
strategy = Astar(problem=problem)

search = TreeSearch(problem=problem,strategy=strategy)

result,node = search.run()

print(result)
print(node.state)
