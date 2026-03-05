from pathlib import Path

from src.Problem import *
from src.Node import *
from src.search import *
from src.strategy import BreadthFirstSearch, GraphBreadthFirstSearch, Astar

problem = EightPuzzle(initial_state=(8,5,3,4,2,6,7,1,0))
strategy = Astar(problem=problem)
search = TreeSearch(problem=problem, strategy=strategy)

result, node = search.run()
print("Path")
path = node.path()
print(path)
print("Soluzione")
state = node.state
print(state)