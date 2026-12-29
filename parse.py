from tokens import Token
 
 
class Parser:
    def __init__(self, tokens):
        # EOF marks the end, so the parser never reads the last token twice
        self.tokens = tokens + [Token("EOF", None)]
        self.idx = 0
        self.token = self.tokens[self.idx]
 
    def factor(self):
        if self.token.type in ("INT", "FLT") or self.token.type.startswith("VAR"):
            return self.token
        elif self.token.value == "(":
            self.move()
            expression = self.boolean_expression()
            if self.token.value != ")":
                raise SyntaxError("Missing )")
            return expression
        elif self.token.value in ("+", "-"):
            operator = self.token
            self.move()
            return [operator, self.factor()]
 
        raise SyntaxError("Expected a number, variable or (")
 
    def term(self):
        left_node = self.factor()
        self.move()
 
        while self.token.value in ("*", "/"):
            operator = self.token
            self.move()
            right_node = self.factor()
            self.move()
            left_node = [left_node, operator, right_node]
 
        return left_node
 
    def expression(self):
        left_node = self.term()
        while self.token.value in ("+", "-"):
            operator = self.token
            self.move()
            right_node = self.term()
            left_node = [left_node, operator, right_node]
 
        return left_node
 
    def comp_expression(self):
        left_node = self.expression()
        while self.token.type == "COMP":
            operator = self.token
            self.move()
            right_node = self.expression()
            left_node = [left_node, operator, right_node]
 
        return left_node
 
    def not_expression(self):
        if self.token.value == "not":
            operator = self.token
            self.move()
            return [operator, self.not_expression()]
 
        return self.comp_expression()
 
    def boolean_expression(self):
        left_node = self.not_expression()
 
        while self.token.value in ("and", "or"):
            operator = self.token
            self.move()
            right_node = self.not_expression()
            left_node = [left_node, operator, right_node]
 
        return left_node
 
    def block(self):
        # <condition> do <statement>
        condition = self.boolean_expression()
        if self.token.value != "do":
            raise SyntaxError("Expected 'do'")
        self.move()
        return condition, self.statement()
 
    def if_statements(self):
        conditions = []
        actions = []
 
        while True:
            self.move()  # skip if / elif
            condition, action = self.block()
            conditions.append(condition)
            actions.append(action)
            if self.token.value != "elif":
                break
 
        if self.token.value == "else":
            self.move()
            if self.token.value != "do":
                raise SyntaxError("Expected 'do' after else")
            self.move()
            return [conditions, actions, self.statement()]
 
        return [conditions, actions]
 
    def while_statement(self):
        self.move()  # skip while
        return list(self.block())
 
    def statement(self):
        if self.token.type == "DECL":
            self.move()
            if not self.token.type.startswith("VAR"):
                raise SyntaxError("Expected a variable name after make")
            left_node = self.token
            self.move()
            if self.token.value != "=":
                raise SyntaxError("Expected =")
            operation = self.token
            self.move()
            return [left_node, operation, self.boolean_expression()]
 
        elif self.token.value == "if":
            return [self.token, self.if_statements()]
 
        elif self.token.value == "while":
            return [self.token, self.while_statement()]
 
        return self.boolean_expression()
 
    def parse(self):
        tree = self.statement()
        if self.token.type != "EOF":
            raise SyntaxError(f"Unexpected: {self.token.value}")
        return tree
 
    def move(self):
        if self.idx < len(self.tokens) - 1:
            self.idx += 1
            self.token = self.tokens[self.idx]
 