class Problem:
    def __init__(self, name):
        self.initial_state = state0 = (list(name.keys()), [], "L")
        self.goal_state = ([], list(name.keys()),"R")
        self.name = name
        self.position_torch_right = "R"
        self.position_torch_left = "L"

    def actions(self, state):
        left, right, torch = state
        actions = []

        if torch == self.position_torch_left:
            # attraversa da sinistra a destra
            left_sorted = sorted(left, key=lambda p: self.name[p])
            # singoli
            for i in range(len(left_sorted)):
                actions.append(("Attraversa", (left_sorted[i],)))
            # coppie
            for i in range(len(left_sorted)):
                for j in range(i + 1, len(left_sorted)):
                    actions.append(("Attraversa", (left_sorted[i], left_sorted[j])))
        else:
            # ritorna da destra a sinistra, più veloce prima
            right_sorted = sorted(right, key=lambda p: self.name[p])
            for p in right_sorted:
                actions.append(("Ritorna", (p,)))
        return actions

    def result(self, state, action):
        left, right, torch = state
        left = left.copy()
        right = right.copy()
        tipo, coppia = action

        if tipo == "Attraversa":
            for p in coppia:
                left.remove(p)
                right.append(p)

            torch = "R"
        if tipo == "Ritorna":
            for p in coppia:
                right.remove(p)
                left.append(p)

            torch = "L"
        return left, right, torch

    def goal_test(self, state):
        return state == self.goal_state

    def cost(self,state,action):
        testo, coppia = action
        temp = [self.name[p] for p in coppia]
        return max(temp)


    def successors(self, state):
        possible_actions = self.actions(state)
        return [(self.result(state,a),a) for a in possible_actions]

    def heuristic(self, state):
        left, right, torch = state
        tempi = sorted([self.name[p] for p in left], reverse=True)
        # somma dei tempi dei due più lenti divisa per 2 (minimo teorico per coppie)
        if len(tempi) <= 1:
            return sum(tempi)
        return tempi[0] + tempi[1] / 2


















