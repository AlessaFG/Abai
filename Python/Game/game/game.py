class Game:
    def __init__(self,initial_state, player):
        self.initial_state = initial_state
        self.player = player

    def actions(self,state):
        return []
    def result(self,state,action):
        return []

    def successors(self,state):
        possible_actions = self.actions(state)
        return [(self.result(state,action),action) for action in possible_actions]

    def teminal_test(self,state):
        return False
    def utility(self,state):
        return 0

    def player_utility(self,state):

        if self.player == 'Max':
            return self.utility(state)
        if self.player == 'Min':
            return -self.utility(state)
        else:
            raise ValueError

    def next_player(self,):
        if self.player == 'Max':
            return 'Min'
        if self.player == 'Min':
            return 'Max'
        else:
            return 0
class DummyGame(Game):
    def __init__(self,initial_state, player):
        if initial_state is None:
            initial_state = 'A'
        self.player = player
        self.initial_state = initial_state
        super(DummyGame,self).__init__(initial_state,player)

    def actions(self,state):
        action = {
            'A' :['a1','a2','a3'],
            'B' :['b1','b2','b3'],
            'C' :['c1','c2','c3'],
            'D' :['d1','d2','d3'],
        }
        return action[state]

    def result(self,state,action):
        result = {
            'A' : {
                'a1' : 'B',
                'a2' : 'C',
                'a3' : 'D',
            },
            'B': {
                'b1' : 'B1',
                'b2' : 'B2',
                'b3' : 'B3',
            },

            'C': {
                'c1' : 'C1',
                'c2' : 'C2',
                'c3' : 'C3',
            },
            'D' : {
                'd1' : 'D1',
                'd2' : 'D2',
                'd3' : 'D3',
            }
        }
        return result[state][action]

    def terminal_test(self,state):
        if state in ('B1','B2','B3','C1','C2','C3','D1','D2','D3'):
            return True
        else:
            return False

    def utility(self,state):
         utility = {
             'B1': 3,
             'B2': 12,
             'B3': 8,
             'C1': 2,
             'C2': 4,
             'C3': 6,
             'D1': 14,
             'D2': 5,
             'D3': 2,
         }
         return utility[state]



