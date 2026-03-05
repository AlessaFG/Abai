from src.local_search import *
from src.problem import EightQueensProblem

initial_state = (0,0,0,0,0,0,0,0)

problem = EightQueensProblem(initial_state)

search = SimulatedAnnealing(problem)

result, state = search.run()

print(state)
print(problem.value(state))



print(problem.actions(initial_state))