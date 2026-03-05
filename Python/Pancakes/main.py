import problem
from problem import *
from search import TreeSearch
from strategy import *
pancake = Problem(initial_state=(3,1,6,4,2,5))
print(pancake.actions((1,2,3,4,5,6)))
print(pancake.result((1,2,3,4,5,6),6))
print(pancake.h((2,1,3,6,5,4)))
print('='*10)
strategy = Astar(problem=pancake)
search = TreeSearch(problem=pancake,strategy=strategy)

result, node = search.run()
print(result)
print(node.path())
print(node.state)