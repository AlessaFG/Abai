import math

class Problem:

    def __init__(self, initial_state, goal_state,environment):
        self.initial_state = initial_state
        self.goal_state = goal_state
        self.environment = environment

    def actions(self,state):
        return self.environment.streets[state]
    def goal_test(self,state):
        return state == self.goal_state
    def result(self,state=None,action=None):
        return action

    def successors(self,state):
        possible_actions = self.actions(state)
        return [(self.result(state,a),a) for a in possible_actions]

    def cost(self,state,action):
        reached_state = self.result(state,action)
        return self.environment.distance(state,reached_state)

    def h(self,state):
        goal_x, goal_y = self.environment.coordinates[self.goal_state]
        x,y = self.environment.coordinates[state]
        return math.sqrt((x - goal_x) ** 2 + (y - goal_y) ** 2)






