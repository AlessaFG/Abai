import strategies
from problem import Problem
from node import Node
from search import *
from strategies import *
from roads import  *

street = Roads(streets=roads_small, coordinates=roads_small_coords)


problem = Problem(initial_state='Terlizzi', goal_state='Bari', environment=street)


strategy = UniformCost()
search = Treesearch(problem=problem,strategy=strategy)

result, node = search.run()
print(result)
print(node.path())

print(node.cost)
