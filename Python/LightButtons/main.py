from problem import Problem
from search import TreeSearch
from strategies import BreadthFirstSearch

state = ['On','Off','On',
         'Off',' ','Off',
         'On','Off','On']

lightbuttons = Problem(initial_state=state)



strategy = BreadthFirstSearch()

search = TreeSearch(problem=lightbuttons, strategy=strategy)

result,node = search.run()

print(node.path())
print(result)
print(node.state)