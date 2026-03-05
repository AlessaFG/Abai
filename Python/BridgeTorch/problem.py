import copy

class Problem:
    def __init__(self,initial_state,environment):
        self.initial_state = initial_state
        self.environment = environment

    def actions(self, state):
        left, position, right = state
        actions = []
        if position == 'L':
            people = left

            for i in range(len(people)):
                for j in range(i + 1, len(people)):
                    actions.append((people[i], people[j]))
        else:
            people = right

            for p in people:
                actions.append((p, ' '))
        return actions

    def result(self, state, action):
        new_state = copy.deepcopy(state)
        left, position, right = new_state
        p1, p2 = action

        if position == 'L':
            source = left
            destination = right
            new_position = 'R'
        else:
            source = right
            destination = left
            new_position = 'L'

        if p2 == ' ':
            if p1 in source:
                source.remove(p1)
                destination.append(p1)
        else:
            if p1 in source and p2 in source:
                source.remove(p1)
                source.remove(p2)
                destination.append(p1)
                destination.append(p2)

        new_state[1] = new_position
        return new_state

    def successors(self,state):
        possible_actions = self.actions(state)
        return [(self.result(state,a),a) for a in possible_actions]

    def goal_test(self, state):
        left, position, right = state
        return left == [] and position == 'R'

    def cost(self,state,action):
        p1,p2 = action
        if p2 == " ":
            return self.environment[p1]
        val1 = self.environment[p1]
        val2 = self.environment[p2]
        return max(val1,val2)


