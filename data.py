class Data:
    def __init__(self):
        self.variables = {}
 
    def read(self, id):
        if id not in self.variables:
            raise NameError(f"Variable '{id}' is not defined")
        return self.variables[id]
 
    def read_all(self):
        return self.variables
 
    def write(self, variable, expression):
        self.variables[variable.value] = expression
 