from game.game import *
from game.search import *

game = DummyGame(initial_state='A',player='Max')
search = Minimax(game=game)

state = game.initial_state
print(state)
first_move = search.next_moves(state)
print(first_move)

# new state
state = game.result(state, first_move)
print(state)
game.player = 'MIN'
second_move = search.next_moves(state)
print(second_move)

final_state = game.result(state, second_move)
print(final_state)