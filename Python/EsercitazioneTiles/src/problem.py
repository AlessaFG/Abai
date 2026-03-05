class Problem:
    def __init__(self,initial_state):
        self.initial_state = initial_state
        self.goal_state = (1,2,3,4,5,6,7,8,0)

    def successors(self,state):
        possible_actions = self.actions(state)
        return [(self.result(state,a),a) for a in possible_actions]

    def actions(self,state):
        action = []
        # Le azioni sono spostare lo
        row, col = self.get_empty(state)

        if row > 0:
            action.append('Up')
        if row < 2:
            action.append('Down')
        if col > 0:
            action.append('Left')
        if col < 2:
            action.append('Right')
        return action



    def get_empty(self,state):
        index = state.index(0)
        row = index //3
        colon = index % 3
        return row, colon


    def result(self,state,action):
        result = []
        row, col = self.get_empty(state) #(2,2)
        new_row = row
        new_col = col
        if action == 'Up':
            new_row = row -1
        if action == 'Down':
            new_row = row +1
        if action == 'Left':
            new_col = col -1
        if action == 'Right':
            new_col = col +1

            new_pos = new_row *3 + new_col
            old_pos = row * 3 + col
        new_state = list(state)
        new_state[old_pos] = state[new_pos]
        new_state[new_pos] = 0
        return tuple(new_state)




    def goal_test(self,state):
        return state == self.goal_state

    def cost(self,state,action):
        return 1

    def h(self,state):
        h = 0
        for index in range(8):
            if state[index] != self.goal_state[index]:
                h +=1
        return h
