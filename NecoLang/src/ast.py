# ==========================================
# AST Nodes
# NecoLang v0.1.0
# ==========================================


# ==========================================
# 基本Node
# ==========================================

class Node:
    """すべてのASTノードの親"""
    pass



# ==========================================
# Expression（式）
# ==========================================

class Expression(Node):
    pass



# -------------------------
# 数値・文字列
# -------------------------

class Literal(Expression):

    def __init__(self, value):

        self.value = value



# -------------------------
# 変数参照
# -------------------------

class Variable(Expression):

    def __init__(self, name):

        self.name = name



# -------------------------
# 二項演算
# -------------------------

class BinaryExpression(Expression):

    def __init__(
        self,
        left,
        operator,
        right
    ):

        self.left = left
        self.operator = operator
        self.right = right



# ==========================================
# Statement（命令）
# ==========================================


# -------------------------
# 表示
# -------------------------

class PrintNode(Node):

    def __init__(
        self,
        line,
        expression
    ):

        self.line = line
        self.expression = expression



# -------------------------
# 変数作成
# -------------------------

class VariableNode(Node):

    def __init__(
        self,
        line,
        name,
        expression
    ):

        self.line = line
        self.name = name
        self.expression = expression



# -------------------------
# += -= *= /=
# -------------------------

class AssignNode(Node):

    def __init__(
        self,
        line,
        name,
        operator,
        expression
    ):

        self.line = line
        self.name = name
        self.operator = operator
        self.expression = expression



# ==========================================
# 条件分岐
# ==========================================

class IfNode(Node):

    def __init__(
        self,
        line,
        condition,
        body,
        elifs=None,
        else_body=None
    ):

        self.line = line

        # もし の条件
        self.condition = condition

        # もし の中身
        self.body = body


        # [
        #   (
        #       条件,
        #       実行内容
        #   )
        # ]
        self.elifs = elifs or []


        # でなければ の中身
        self.else_body = else_body

class RepeatNode(Node):

    def __init__(self, line, count, body):

        self.line = line
        self.count = count
        self.body = body