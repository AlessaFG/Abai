class EightPuzzle:
    def __init__(self,initial_state):
        self.initial_state = initial_state
        self.goal_state = (1,2,3,4,5,6,7,8,0)

    def get_empty_tile(self,state):
        pos = state.index(0)
        row = pos //3
        col = pos % 3
        return row,col

    def successors(self,state):
        possible_actions = self.action(state)
        return [(self.result(state,a),a)for a in possible_actions]

    def action(self,state):
        actions = []

        row,col = self.get_empty_tile(state)
        if row > 0:
            actions.append('Up')
        if row <2 :
            actions.append('Down')
        if col < 2:
            actions.append('Right')
        if col >0 :
            actions.append('Left')
        return actions

    def result(self,state,action):
        row,col = self.get_empty_tile(state)
        new_row = row
        new_col = col

        if action == 'Up':
            new_row = row -1
        if action == 'Down':
            new_row = row +1
        if action == 'Right':
            new_col = col +1
        if action == 'Left':
            new_col = col -1

        new_position = new_row * 3 + new_col
        old_position = row * 3 + col
        new_state = list(state)
        new_state[old_position] = state[new_position]
        new_state[new_position] = 0
        return tuple(new_state)

    def goal_test(self,state):
        return state == self.goal_state

    def cost(self,state,action):
        return 1

    def h(self,state):

        h=0
        for index in range(8):
            if state[index] != self.goal_state[index]:
                h+=1
        return h



