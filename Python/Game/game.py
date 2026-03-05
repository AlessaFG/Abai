class Game:
    def __init__(self, size=3):
        self.size = size
        self.player = 'X'
        self.initial_state = [' '] * (size*size)

    def successors(self,state):
        possible_actions = self.actions(state)
        return [(self.result(state,a),a) for a in possible_actions]

    def actions(self,state):
        return [i for i, cell in enumerate(state) if cell == ' '] #ritorna tutte le caselle vuole

    def result(self,state,action):
        new_state = state.copy()
        new_state[action] = self.player
        return new_state

    def check_winner(self, state):
        for i in range(0, len(state), self.size):
            row = state[i:i + self.size]
            if ' ' not in row and len(set(row)) == 1:
                return row[0]

        for col in range(self.size):
            column = [state[row * self.size + col] for row in range(self.size)]
            if ' ' not in column and len(set(column)) == 1:
                return column[0]

        main_diag = state[0: self.size ** 2: self.size + 1]
        if ' ' not in main_diag and len(set(main_diag)) == 1:
            return main_diag[0]

        anti_diag = state[self.size - 1: self.size ** 2 - 1: self.size - 1]
        if ' ' not in anti_diag and len(set(anti_diag)) == 1:
            return anti_diag[0]

        return None

    def terminal_test(self, state):
        return self.check_winner(state) is not None or ' ' not in state

    def utility(self, state):
        winner = self.check_winner(state)
        if winner == 'X':
            return 1
        elif winner == 'O':
            return -1
        else:
            return 0

    def next_player(self):
        if self.player == 'X':
            self.player = 'O'
        else:
            self.player = 'X'




