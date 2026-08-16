# ==========================================
# Interpreter
# NecoLang v0.1.0
# ==========================================

from src.ast import (
    Literal,
    Variable,
    BinaryExpression,
    PrintNode,
    VariableNode,
    AssignNode,
    IfNode,
    RepeatNode
)


class Interpreter:

    def __init__(self):

        self.variables = {}

    # =====================================
    # 実行
    # =====================================

    def execute(self, node):

        # -------------------------
        # 複数ノード
        # -------------------------

        if isinstance(node, list):

            for item in node:

                self.execute(item)

            return

        # -------------------------
        # 表示
        # -------------------------

        if isinstance(node, PrintNode):

            value = self.evaluate(
                node.expression
            )

            print(value)

            return

        # -------------------------
        # 変数
        # -------------------------

        if isinstance(node, VariableNode):

            value = self.evaluate(
                node.expression
            )

            self.variables[node.name] = value

            return

        # -------------------------
        # 代入
        # += -= *= /=
        # -------------------------

        if isinstance(node, AssignNode):

            old = self.variables.get(
                node.name,
                0
            )

            value = self.evaluate(
                node.expression
            )

            if node.operator == "+=":

                self.variables[node.name] = (
                    old + value
                )

            elif node.operator == "-=":

                self.variables[node.name] = (
                    old - value
                )

            elif node.operator == "*=":

                self.variables[node.name] = (
                    old * value
                )

            elif node.operator == "/=":

                if value == 0:

                    raise Exception(
                        "0で割ることはできません"
                    )

                self.variables[node.name] = (
                    old / value
                )

            else:

                raise Exception(
                    f"未対応の代入演算子: "
                    f"{node.operator}"
                )

            return

        # -------------------------
        # IF
        # -------------------------

        if isinstance(node, IfNode):

            # IF

            if self.evaluate(
                node.condition
            ):

                self.execute(
                    node.body
                )

                return

            # ELIF

            for condition, body in node.elifs:

                if self.evaluate(
                    condition
                ):

                    self.execute(
                        body
                    )

                    return

            # ELSE

            if node.else_body is not None:

                self.execute(
                    node.else_body
                )

            return

        # -------------------------
        # REPEAT
        # -------------------------

        if isinstance(node, RepeatNode):

            count = self.evaluate(
                node.count
            )

            if not isinstance(
                count,
                int
            ):

                raise Exception(
                    "繰り返し回数は整数である必要があります"
                )

            if count < 0:

                raise Exception(
                    "繰り返し回数は0以上である必要があります"
                )

            for _ in range(count):

                self.execute(
                    node.body
                )

            return

        # -------------------------
        # 未対応ノード
        # -------------------------

        if node is None:

            return

        raise Exception(
            f"未対応のノードです: "
            f"{type(node).__name__}"
        )

    # =====================================
    # 式評価
    # =====================================

    def evaluate(self, node):

        # -------------------------
        # 値
        # -------------------------

        if isinstance(
            node,
            Literal
        ):

            return node.value

        # -------------------------
        # 変数
        # -------------------------

        if isinstance(
            node,
            Variable
        ):

            if node.name in self.variables:

                return self.variables[
                    node.name
                ]

            raise Exception(
                f"ネームエラー: "
                f"{node.name} は存在しません"
            )

        # -------------------------
        # 二項演算
        # -------------------------

        if isinstance(
            node,
            BinaryExpression
        ):

            left = self.evaluate(
                node.left
            )

            right = self.evaluate(
                node.right
            )

            op = node.operator

            # -------------------------
            # 加算
            # -------------------------

            if op == "+":

                if (
                    isinstance(left, str)
                    or isinstance(right, str)
                ):

                    return (
                        str(left)
                        +
                        str(right)
                    )

                return left + right

            # -------------------------
            # 減算
            # -------------------------

            if op == "-":

                return left - right

            # -------------------------
            # 乗算
            # -------------------------

            if op == "*":

                return left * right

            # -------------------------
            # 除算
            # -------------------------

            if op == "/":

                if right == 0:

                    raise Exception(
                        "0で割ることはできません"
                    )

                return left / right

            # -------------------------
            # 比較
            # -------------------------

            if op == "==":

                return left == right

            if op == "!=":

                return left != right

            if op == ">":

                return left > right

            if op == "<":

                return left < right

            if op == ">=":

                return left >= right

            if op == "<=":

                return left <= right

            raise Exception(
                f"未対応の演算子: {op}"
            )

        # -------------------------
        # 不明な式
        # -------------------------

        raise Exception(
            f"評価できない式です: "
            f"{type(node).__name__}"
        )