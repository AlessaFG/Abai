# This is a sample Python script.
import random

from search import TreeSearch
from strategies import *

from problem import Problem


state = [3,2,1,5,6,4]
random.shuffle(state)
print(state)
problem = Problem(initial_state=state,goal_state=None)

strategy = BreadthFirstSearch()

search = TreeSearch(problem=problem,strategy=strategy)

result,node = search.run()
print(result)
print(node.path())
print(node.state)

