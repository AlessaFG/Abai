from game import Game, TicTacToe
from minimax import *



game = TicTacToe(size = 3)

print("="*20)
search = AlphaBeta(game = game)
print(search.run())

print(game.check_winner(game.initial_state))
print(range(3))