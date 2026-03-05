
class DifferentValue:
    def __init__(self,var1,var2):
        self.var1 = var1
        self.var2 = var2

    def check(self,assignment):
        value1 = assignment.get(self.var1)
        value2 = assignment.get(self.var2)
        if self.var1 in assignment and self.var2 in assignment:
            return value1 != value2
        return True
class FixedValue:
    def __init__(self,var,value):
        self.var = var
        self.value = value

    def check(self,assignment):
        if self.var in assignment:
            return assignment[self.var] == self.value
        return True

class SumColors:
    def __init__(self,color, limit):
        self.color = color
        self.limit = limit

    def check(self,assignment):
        if len(assignment) == 7:
            count = 0
            for var in assignment:
                if assignment[var] == self.color:
                    count += 1
            return count == self.limit
        return True





