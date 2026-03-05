import sys

from roads import roads,roads_coordinates, Street

from problem import Problem
from search import TreeSearch
from strategy import *

street = Street(streets=roads, coordinates=roads_coordinates)

problem = Problem(initial_state='Andria', goal_state='Modugno',environment=street)



strategy = Astar(problem)
search = TreeSearch(problem=problem, strategy=strategy)


result, solution = search.run()
print(result)
print(solution.path())
print(solution.cost)

