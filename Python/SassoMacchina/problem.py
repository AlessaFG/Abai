from cmath import inf


class Problem:
    def __init__(self, initial_state):
        self.N = 5  # dimensione griglia
        self.initial_state = initial_state

        # stato goal: 1 nell'ultima cella
        self.goal_state = (
            0,0,0,0,0,
            0,0,0,0,0,
            0,0,0,0,0,
            0,0,0,0,0,
            0,0,0,0,1
        )

        # esempi di stati "roccia" (puoi aggiungerne altri)
        self.rock = (
            0,0,0,0,0,
            0,1,0,0,0,
            0,0,0,0,0,
            0,0,0,0,0,
            0,0,0,0,0
        )

        self.rock1 = (
            1,0,0,0,0,
            0,0,0,0,0,
            0,0,0,0,0,
            0,0,0,0,0,
            0,0,0,0,0
        )

        self.rock2 = (
            0,0,0,0,0,
            0,0,0,0,0,
            0,0,0,0,0,
            1,0,0,0,0,
            0,0,0,0,0
        )

        self.rock3 = (
            0, 0, 0, 0, 0,
            0, 0, 0, 0, 0,
            0, 0, 0, 0, 0,
            0, 0, 1, 0, 0,
            0, 0, 0, 0, 0
        )

        self.rock4 = (
            0, 0, 0, 0, 1,
            0, 0, 0, 0, 0,
            0, 0, 0, 0, 0,
            0, 0, 0, 0, 0,
            0, 0, 0, 0, 0
        )

        self.rock5 = (
            0, 0, 0, 0, 0,
            0, 0, 0, 0, 0,
            0, 0, 0, 0, 1,
            0, 0, 0, 0, 0,
            0, 0, 0, 0, 0
        )
        self.rock6 = (
            0, 0, 0, 0, 0,
            0, 0, 0, 0, 0,
            0, 0, 0, 0, 0,
            0, 0, 0, 1, 0,
            0, 0, 0, 0, 0
        )

        self.rock7 = (
            0, 0, 0, 0, 0,
            0, 0, 0, 0, 0,
            0, 0, 0, 1, 0,
            0, 0, 0, 0, 0,
            0, 0, 0, 0, 0
        )

    def get_position_car(self, state):
        index = state.index(1)
        row = index // self.N
        column = index % self.N
        return row, column

    def action(self, state):
        actions = []
        row, column = self.get_position_car(state)

        if row < self.N - 1:
            actions.append("Down")
        if row > 0:
            actions.append("Up")
        if column > 0:
            actions.append("Left")
        if column < self.N - 1:
            actions.append("Right")

        return actions

    def result(self, state, action):
        row, column = self.get_position_car(state)
        new_row, new_column = row, column

        if action == "Up":
            new_row -= 1
        elif action == "Down":
            new_row += 1
        elif action == "Left":
            new_column -= 1
        elif action == "Right":
            new_column += 1

        new_pos = new_row * self.N + new_column
        old_pos = row * self.N + column

        new_state = list(state)
        new_state[old_pos] = state[new_pos]
        new_state[new_pos] = 1

        return tuple(new_state)

    def successors(self, state):
        return [(self.result(state, a), a) for a in self.action(state)]

    def cost(self, state, action):
        if state in (self.rock, self.rock1, self.rock2, self.rock3, self.rock4,self.rock5, self.rock6, self.rock7):
            return inf
        return 1

    def goal_test(self, state):
        return state == self.goal_state
