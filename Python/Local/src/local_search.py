import math
import random
from src.node import Node
class HillClimbProblem:
    def __init__(self, problem):
        self.problem = problem

    def run(self):

        node = Node(state=self.problem.initial_state,parent=None, action=None, cost=0, depth=0)

        while True:

            new_states = self.problem.successors(node.state)

            if not new_states:
                return 'Stop sei gay', node.state

            best_neighbor, best_action = max(new_states, key=lambda x: self.problem.value(x[0]))

            if self.problem.value(node.state) >= self.problem.value(best_neighbor):
                return 'Ok', node.state

            node = node.expand(state=best_neighbor,action=best_action,cost=1)

class SimulatedAnnealing:

    def __init__(self, problem,min_temp=0, max_time=1000, lam=0.01):
        self.problem = problem
        self.min_temp = min_temp
        self.max_time = max_time
        self.lam = lam



    def run(self,initial_temp=100):
        time = 0
        temp = initial_temp

        node = Node(state=self.problem.initial_state,parent=None, action=None, cost=0, depth=0)

        while temp > self.min_temp and time < self.max_time:
            new_states = self.problem.successors(node.state)
            if not new_states:
                return 'Ok', node.state

            selected_neighbor, selected_action = random.choice(new_states)
            score_diff = self.problem.value(selected_neighbor)-self.problem.value(node.state)

            if score_diff >0 or random.uniform(0,1) < math.exp(score_diff/temp):
                node = node.expand(state=selected_neighbor,action=selected_action,cost=1)
                time += 1
                temp = initial_temp*math.exp(-self.lam*time)
        print(temp)
        return 'Stop', node.state






