# In un gioco le cose da passare all'inizio sono lo stato iniziale e il terminal_test
from wsgiref.util import request_uri


class Game:
    def __init__(self, initial_state, terminal_state = None):
        self.initial_state = initial_state
        self.terminal_state = terminal_state
        self.player = "MAX"

    def successors(self, state):
        possible_actions = self.actions(state)
        return [(self.result(state,a),a) for a in possible_actions]

    def next_player(self):
        if self.player == 'MAX':
            self.player = 'MIN'
        else:
            self.player = 'MAX'

    def actions(self, state):
        """
        Given a state return the list of possible actions
        @param state: a state of the game
        @return: a list
        """
        actions = {
            'A': ['a1', 'a2', 'a3'],
            'B': ['b1', 'b2', 'b3'],
            'C': ['c1', 'c2', 'c3'],
            'D': ['d1', 'd2', 'd3'],
        }
        if state in actions:
            return actions[state]
        else:
            return []

    def result(self, state, action):
        """
        Given a state and an action returns the reached state
        @param state: a state of the game
        @param action: a possible action in the state
        @return: a new state
        """
        result = {
            'A': {
                'a1': 'B',
                'a2': 'C',
                'a3': 'D'},
            'B': {
                'b1': 'B1',
                'b2': 'B2',
                'b3': 'B3'},
            'C': {
                'c1': 'C1',
                'c2': 'C2',
                'c3': 'C3'},
            'D': {
                'd1': 'D1',
                'd2': 'D2',
                'd3': 'D3'},
        }
        return result[state][action]

    def terminal_test(self, state):
        """
        Returns True if the state is a final state (the game is over), False otherwise
        @param state: a state of the game
        @return: True or False
        """
        if state in ('B1', 'B2', 'B3', 'C1', 'C2', 'C3', 'D1', 'D2', 'D3'):
            return True
        else:
            return False

    def utility(self, state):
        """
        Given a state returns its utility
        @param state: a state of the game
        @return: a utility value (integer)
        """
        utility = {'B1': 3,
                   'B2': 12,
                   'B3': 8,
                   'C1': 2,
                   'C2': 4,
                   'C3': 6,
                   'D1': 14,
                   'D2': 5,
                   'D3': 2}
        return utility[state]

class TicTacToe:
    def __init__(self, size):
        self.size = size
        self.initial_state = [' '] * (size*size)
        self.player = 'X'


    def actions(self, state):
        actions = []

        for i , ceil in enumerate(state):
            if ceil == ' ':
                actions.append(i)
        return actions

    def successors(self, state):
        possible_actions = self.actions(state)
        return [(self.result(state, a), a) for a in possible_actions]

    def result(self, state, action):
        # quando parti con uno stato vuoto dei per forza fare la copia
        new_state = state.copy()
        new_state[action] = self.player
        return new_state

    def check_winner(self, state):
        s = self.size

        lines = []

        # righe
        for r in range(s):
            lines.append(state[r * s:(r + 1) * s])

        # colonne
        for c in range(s):
            lines.append([state[r * s + c] for r in range(s)])

        # diagonale principale
        lines.append([state[i * s + i] for i in range(s)])

        # diagonale secondaria
        lines.append([state[i * s + (s - 1 - i)] for i in range(s)])

        for line in lines:
            if line[0] != ' ' and all(cell == line[0] for cell in line):
                return line[0]

        return None

    def terminal_test(self, state):
        return self.check_winner(state) or ' ' not in state

    def utility(self, state):
        if self.player == 'X':
            return 1
        if self.player == 'O':
            return -1
        else:
            return 0

    def next_player(self):
        if self.player == 'X':
            self.player = 'O'
        elif self.player == 'O':
            self.player = 'X'




