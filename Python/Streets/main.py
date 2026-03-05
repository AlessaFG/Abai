from re import search

from input.roads import *
from src.Problem import *
from src.Node import *
from src.search import TreeSearch
from src.strategies import *
from input import *
streets = Road(streets=roads_small, coordinates=roads_coordinates)
map = Problem('Terlizzi','Bari',environment=streets)
strategy = GraphBreadthFirstSearch()

search = TreeSearch(problem=map,strategy=strategy)

result, path = search.run()
print(result)
print(path)