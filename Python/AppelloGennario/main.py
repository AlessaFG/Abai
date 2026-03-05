from compression.zstd import Strategy

from problem import Problem
from search import *
from strategy import *
template = {
    "Marco" : 1,
    "Carlo" : 2,
    "Alberto" : 5,
    "Stefano" : 10

}


problem = Problem(template)
strategy = Astar(problem=problem)

search = TreeSearch(problem, strategy)




result, node = search.run()
print(result)
print(node.path())
print(node.cost)
