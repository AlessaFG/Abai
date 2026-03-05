import copy


class Problem:
    def __init__(self, initial_state, goal_state):
        self.initial_state = initial_state
        self.goal_state = goal_state

    def actions(self,state):
        actions = list(range(len(self.initial_state)))
        return actions


    def result(self,state,action):
        new_state = copy.deepcopy(state)
        result = new_state[:action]+list(reversed(new_state[action:]))
        return result


    def goal_test(self,state):
        return state == sorted(state)


    def successors(self,state):
        possible_actions = self.actions(state)
        return [(self.result(state,a),a) for a in possible_actions]

    def cost(self,state,action):
        return 1