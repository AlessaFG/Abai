from alphabeta import AlphaBeta
from game import Game
from minimax import Minimax

game = Game(size=3)

#search = Minimax(game=game)

search = AlphaBeta(game=game)

print(search.run())
