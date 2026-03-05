class Problem:
    def __init__(self, initial_state):
        self.initial_state = initial_state
        self.goal_state = 4
        self.size = (6, 3, 8, 9, 12, 7)


    def actions(self, state):
        jugs =  range(len(state))
        return ([("Fill",i) for i in jugs if state[i] < self.size[i]] +
                [("Dump",i) for i in jugs if state[i]] +
                [("Pour",i,j) for i in jugs if state[i] for j in jugs if i !=j])

    def result(self, state, action):
        result = list(state)
        azione, jug, *_ = action
        if azione == "Fill":
            result[jug] = self.size[jug]
        elif azione == "Dump":
            result[jug] = 0
        elif azione == "Pour":
            jug2 = action[2]
            amout = min(state[jug], self.size[jug2] - state[jug2])
            result[jug] -= amout
            result[jug2] += amout
        return tuple(result)

    def goal_test(self, state):
        return state[3] == self.goal_state


    def successors(self, state):
        possible_actions = self.actions(state)
        return [(self.result(state,a),a)for a in possible_actions]
    def cost(self, state, action):
        return 1
