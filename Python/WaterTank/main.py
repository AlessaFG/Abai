from compression.zstd import Strategy
from unittest import result

from problem import Problem
from search import TreeSearch
from strategy import BreadthFirstSearch
initial_state = (0, 0, 0, 0,0,0)

problem = Problem(initial_state=initial_state)

strategy = BreadthFirstSearch()

search = TreeSearch(problem=problem, strategy=strategy)

result, node = search.run()
print(result)
print(node.path())
print(node.state)
