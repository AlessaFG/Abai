import copy


class Problem:
    def __init__(self, initial_state):
        self.initial_state = initial_state


    def actions(self, state):
        action = []
        for pos,val in enumerate(state):
            if val != ' ':
                action.append(pos)
        return action


    def result(self, state, action):
        size = 3
        new_state = copy.deepcopy(state)
        # se stesso
        self.change_value(new_state, action)
        #sopra
        if action - 3 >= 0:
            self.change_value(new_state, action - size)

        if action + size < len(new_state):
            self.change_value(new_state, action + size)
        if action % size != 0:
            self.change_value(new_state, action -1)
        if (action+1) % size != 0:
            self.change_value(new_state, action + 1)
        return new_state

    def change_value(self,state,action):
        if state[action] == 'On':
            state[action] ='Off'
        elif state[action] =='Off':
            state[action] ='On'


    def successors(self, state):
        possible_actions = self.actions(state)
        return [(self.result(state,a),a) for a in possible_actions]

    def goal_test(self, state):
        queue = [s for s in state if s == 'On']
        return len(queue) == len(state)-1

    def cost(self, state, action):
        return 1



