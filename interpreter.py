from tokens import Integer, Float, Reserved
 
 
class Interpreter:
    def __init__(self, tree, base):
        self.tree = tree
        self.data = base
 
    def read_INT(self, value):
        return int(value)
 
    def read_FLT(self, value):
        return float(value)
 
    def read_value(self, token):
        # A variable is replaced by the value stored in it
        if token.type.startswith("VAR"):
            token = self.data.read(token.value)
        return getattr(self, f"read_{token.type}")(token.value)
 
    def make_token(self, output):
        return Integer(output) if isinstance(output, int) else Float(output)
 
    def compute_bin(self, left, op, right):
        if op.value == "=":
            value = self.make_token(self.read_value(right))
            left.type = f"VAR({value.type})"
            self.data.write(left, value)
            return self.data.read_all()
 
        left = self.read_value(left)
        right = self.read_value(right)
 
        if op.value == "+":
            output = left + right
        elif op.value == "-":
            output = left - right
        elif op.value == "*":
            output = left * right
        elif op.value == "/":
            output = left / right
        elif op.value == ">":
            output = 1 if left > right else 0
        elif op.value == ">=":
            output = 1 if left >= right else 0
        elif op.value == "<":
            output = 1 if left < right else 0
        elif op.value == "<=":
            output = 1 if left <= right else 0
        elif op.value == "?=":
            output = 1 if left == right else 0
        elif op.value == "and":
            output = 1 if left and right else 0
        elif op.value == "or":
            output = 1 if left or right else 0
        else:
            raise SyntaxError(f"Unknown operator: {op.value}")
 
        return self.make_token(output)
 
    def compute_unary(self, operator, operand):
        operand = self.read_value(operand)
 
        if operator.value == "+":
            output = +operand
        elif operator.value == "-":
            output = -operand
        else:  # not
            output = 1 if not operand else 0
 
        return self.make_token(output)
 
    def interpret(self, tree=None):
        if tree is None:
            tree = self.tree
 
        # A single number or variable
        if not isinstance(tree, list):
            if tree.type.startswith("VAR"):
                return self.data.read(tree.value)
            return tree
 
        if isinstance(tree[0], Reserved):
            if tree[0].value == "if":
                for idx, condition in enumerate(tree[1][0]):
                    if self.interpret(condition).value == 1:
                        return self.interpret(tree[1][1][idx])
 
                if len(tree[1]) == 3:
                    return self.interpret(tree[1][2])
                return
 
            elif tree[0].value == "while":
                while self.interpret(tree[1][0]).value == 1:
                    result = self.interpret(tree[1][1])
                    if result is not None:
                        print(result)
                return
 
        # Unary operation
        if len(tree) == 2:
            operand = tree[1]
            if isinstance(operand, list):
                operand = self.interpret(operand)
            return self.compute_unary(tree[0], operand)
 
        # Binary operation (post-order: left, right, then operator)
        left_node = tree[0]
        if isinstance(left_node, list):
            left_node = self.interpret(left_node)
 
        right_node = tree[2]
        if isinstance(right_node, list):
            right_node = self.interpret(right_node)
 
        return self.compute_bin(left_node, tree[1], right_node)
 