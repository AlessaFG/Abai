from compression.zstd import Strategy

from problem import Problem
from search import TreeSearch
from strategies import UniformCost

speed_person = {
    'Anna' :10,
    'Enza' :5,
    'Matteo':2,
    'Pino' :1
}

initial_state = [['Anna','Enza','Matteo','Pino'],'L',[]]

problem = Problem(initial_state=initial_state,environment=speed_person)

print(problem.cost(initial_state,('Anna',' ')))
print(problem.actions(initial_state))

strategy = UniformCost()

search = TreeSearch(problem=problem,strategy=strategy)

result, node = search.run()
print(result)
print(node.path())
print(node.cost)
