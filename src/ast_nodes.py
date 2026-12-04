"""Contrato compartido del AST. Los cuerpos son listas de sentencias."""
class ASTNode:
    def __init__(self, lineno=0):
        self.lineno = lineno

    def children(self):
        for name, value in vars(self).items():
            if isinstance(value, ASTNode):
                yield name, value
            elif isinstance(value, list):
                for i, item in enumerate(value):
                    if isinstance(item, ASTNode):
                        yield f'{name}[{i}]', item

class ProgramNode(ASTNode):
    def __init__(self, statements):
        super().__init__(1)
        self.statements = statements

class AssignNode(ASTNode):
    def __init__(self, var_name, expr, lineno=0):
        super().__init__(lineno)
        self.var_name, self.expr = var_name, expr

class DeclNode(AssignNode):
    def __init__(self, type_name, var_name, expr=None, lineno=0):
        super().__init__(var_name, expr, lineno)
        self.type_name = type_name

class BinOpNode(ASTNode):
    def __init__(self, op, left, right, lineno=0):
        super().__init__(lineno)
        self.op, self.left, self.right = op, left, right

class UnaryOpNode(ASTNode):
    def __init__(self, op, expr, lineno=0):
        super().__init__(lineno)
        self.op, self.expr = op, expr

class LiteralNode(ASTNode):
    def __init__(self, value, lineno=0):
        super().__init__(lineno)
        self.value = value

class VarNode(ASTNode):
    def __init__(self, var_name, lineno=0):
        super().__init__(lineno)
        self.var_name = var_name

class IfNode(ASTNode):
    def __init__(self, cond, then_body, else_body=None, lineno=0):
        super().__init__(lineno)
        self.cond, self.then_body, self.else_body = cond, then_body, else_body

class WhileNode(ASTNode):
    def __init__(self, cond, body, lineno=0):
        super().__init__(lineno)
        self.cond, self.body = cond, body

class ReadNode(ASTNode):
    def __init__(self, var_name, lineno=0):
        super().__init__(lineno)
        self.var_name = var_name

class PrintNode(ASTNode):
    def __init__(self, expr, lineno=0):
        super().__init__(lineno)
        self.expr = expr

class ErrorNode(ASTNode):
    """Marcador de recuperación: nunca se traduce a TAC válido."""