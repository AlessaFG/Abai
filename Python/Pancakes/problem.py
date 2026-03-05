import random

class Problem:
    def __init__(self, initial_state):
        self.initial_state = initial_state

    def actions(self, state):
        return range(2,len(state)+1)

    def result(self, state, action):
        return tuple(list(reversed(state[:action])) + list(state[action:]))

    def goal_test(self, state):
        return state == (1,2,3,4,5,6)

    def successors(self, state):
        possible_actions = self.actions(state)
        return [(self.result(state,a),a) for a in possible_actions]

    def h(self,state):
        return sum(abs(state[i] - state[i - 1]) > 1 for i in range(1, len(state)))

    def cost(self,state,action):
        return 1
