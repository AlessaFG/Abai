class Minimax:
    def __init__(self,game):
        self.game = game

    def max_value(self,state):
        if self.game.terminal_test(state):
            return self.game.utility(state)
        values = [self.min_value(s) for s, a in self.game.successors(state)]
        return max(values)

    def min_value(self,state):
        if self.game.terminal_test(state):
            return self.game.utility(state)
        values = [self.max_value(s) for s, a in self.game.successors(state)]
        return min(values)

    def next_moves(self,state):
        moves = self.game.actions(state)
        return max(moves, key=lambda move: self.min_value(self.game.result(state,move)))