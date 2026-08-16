# ==========================================
# Parser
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
    RepeatNode,
)


class Parser:

    # =====================================
    # 全体解析
    # =====================================

    def parse(self, tokens):

        ast = []

        i = 0

        while i < len(tokens):

            node, i = self.parse_statement_block(
                tokens,
                i
            )

            if node:
                ast.append(node)

        return ast

    # =====================================
    # 文解析
    # =====================================

    def parse_statement_block(self, tokens, i):

        if i >= len(tokens):
            return None, i

        token = tokens[i]

        # ------------------------
        # PRINT
        # ------------------------

        if token.command == "PRINT":

            return (
                PrintNode(
                    token.line,
                    self.parse_expression(
                        token.args
                    )
                ),
                i + 1
            )

        # ------------------------
        # VAR
        # ------------------------

        if token.command == "VAR":

            name, value = token.args

            return (
                VariableNode(
                    token.line,
                    name,
                    self.parse_expression(value)
                ),
                i + 1
            )

        # ------------------------
        # ASSIGN
        # ------------------------

        if token.command == "ASSIGN":

            name, op, value = token.args

            return (
                AssignNode(
                    token.line,
                    name,
                    op,
                    self.parse_expression(value)
                ),
                i + 1
            )

        # ------------------------
        # IF
        # ------------------------

        if token.command == "IF":

            return self.parse_if(
                tokens,
                i
            )

        # ------------------------
        # REPEAT
        # ------------------------

        if token.command == "REPEAT":

            return self.parse_repeat(
                tokens,
                i
            )

        # ------------------------
        # END
        # ------------------------

        if token.command == "END":

            return None, i + 1

        # ------------------------
        # ELIF
        # ------------------------

        if token.command == "ELIF":

            return None, i

        # ------------------------
        # ELSE
        # ------------------------

        if token.command == "ELSE":

            return None, i

        # ------------------------
        # UNKNOWN
        # ------------------------

        raise Exception(
            f"{token.line}行目: 文法エラー\n"
            f"{token.args}"
        )

    # =====================================
    # IF解析
    # =====================================

    def parse_if(self, tokens, i):

        token = tokens[i]

        condition = self.parse_expression(
            token.args
        )

        body = []

        elifs = []

        else_body = None

        i += 1

        # ---------------------------------
        # IF本体
        # ---------------------------------

        while (
            i < len(tokens)
            and tokens[i].command not in [
                "ELIF",
                "ELSE",
                "END"
            ]
        ):

            node, i = self.parse_statement_block(
                tokens,
                i
            )

            if node is not None:
                body.append(node)

        # ---------------------------------
        # ELIF
        # ---------------------------------

        while (
            i < len(tokens)
            and tokens[i].command == "ELIF"
        ):

            elif_token = tokens[i]

            elif_condition = self.parse_expression(
                elif_token.args
            )

            elif_body = []

            i += 1

            while (
                i < len(tokens)
                and tokens[i].command not in [
                    "ELIF",
                    "ELSE",
                    "END"
                ]
            ):

                node, i = self.parse_statement_block(
                    tokens,
                    i
                )

                if node is not None:
                    elif_body.append(node)

            elifs.append(
                (
                    elif_condition,
                    elif_body
                )
            )

        # ---------------------------------
        # ELSE
        # ---------------------------------

        if (
            i < len(tokens)
            and tokens[i].command == "ELSE"
        ):

            else_body = []

            i += 1

            while (
                i < len(tokens)
                and tokens[i].command != "END"
            ):

                node, i = self.parse_statement_block(
                    tokens,
                    i
                )

                if node is not None:
                    else_body.append(node)

        # ---------------------------------
        # END
        # ---------------------------------

        if (
            i >= len(tokens)
            or tokens[i].command != "END"
        ):

            raise Exception(
                f"{token.line}行目: 終了がありません"
            )

        return (
            IfNode(
                token.line,
                condition,
                body,
                elifs,
                else_body
            ),
            i + 1
        )

    # =====================================
    # REPEAT解析
    # =====================================

    def parse_repeat(self, tokens, i):

        token = tokens[i]

        count = self.parse_expression(
            token.args
        )

        body = []

        i += 1

        # ---------------------------------
        # REPEAT本体
        # ---------------------------------

        while (
            i < len(tokens)
            and tokens[i].command != "END"
        ):

            node, i = self.parse_statement_block(
                tokens,
                i
            )

            if node is not None:
                body.append(node)

        # ---------------------------------
        # END
        # ---------------------------------

        if (
            i >= len(tokens)
            or tokens[i].command != "END"
        ):

            raise Exception(
                f"{token.line}行目: 終了がありません"
            )

        return (
            RepeatNode(
                token.line,
                count,
                body
            ),
            i + 1
        )

    # =====================================
    # 式解析
    # =====================================

    def parse_expression(self, text):

        text = text.strip()

        # ---------------------------------
        # 比較演算子
        # ---------------------------------

        for op in [
            ">=",
            "<=",
            "==",
            "!=",
            ">",
            "<"
        ]:

            pos = self.find_operator(
                text,
                op
            )

            if pos != -1:

                return BinaryExpression(
                    self.parse_expression(
                        text[:pos]
                    ),
                    op,
                    self.parse_expression(
                        text[pos + len(op):]
                    )
                )

        return self.parse_addition(text)

    # =====================================
    # 加算・減算
    # =====================================

    def parse_addition(self, text):

        pos = self.find_operator(
            text,
            [
                "+",
                "-"
            ]
        )

        if pos != -1:

            return BinaryExpression(
                self.parse_addition(
                    text[:pos]
                ),
                text[pos],
                self.parse_multiplication(
                    text[pos + 1:]
                )
            )

        return self.parse_multiplication(
            text
        )

    # =====================================
    # 乗算・除算
    # =====================================

    def parse_multiplication(self, text):

        pos = self.find_operator(
            text,
            [
                "*",
                "/"
            ]
        )

        if pos != -1:

            return BinaryExpression(
                self.parse_multiplication(
                    text[:pos]
                ),
                text[pos],
                self.parse_primary(
                    text[pos + 1:]
                )
            )

        return self.parse_primary(
            text
        )

    # =====================================
    # 基本値
    # =====================================

    def parse_primary(self, text):

        text = text.strip()

        # ---------------------------------
        # 括弧
        # ---------------------------------

        if (
            text.startswith("(")
            and text.endswith(")")
        ):

            return self.parse_expression(
                text[1:-1]
            )

        # ---------------------------------
        # 整数
        # ---------------------------------

        if text.isdigit():

            return Literal(
                int(text)
            )

        # ---------------------------------
        # 負の整数
        # ---------------------------------

        if (
            text.startswith("-")
            and text[1:].isdigit()
        ):

            return Literal(
                int(text)
            )

        # ---------------------------------
        # 文字列
        # ---------------------------------

        if (
            text.startswith('"')
            and text.endswith('"')
        ):

            return Literal(
                text[1:-1]
            )

        # ---------------------------------
        # 変数
        # ---------------------------------

        return Variable(
            text
        )

    # =====================================
    # 演算子検索
    # =====================================

    def find_operator(
        self,
        text,
        operators
    ):

        if isinstance(
            operators,
            str
        ):

            operators = [
                operators
            ]

        inside_string = False

        depth = 0

        for i in range(
            len(text) - 1,
            -1,
            -1
        ):

            c = text[i]

            # ---------------------------------
            # 文字列
            # ---------------------------------

            if c == '"':

                inside_string = not inside_string

                continue

            if inside_string:
                continue

            # ---------------------------------
            # 括弧
            # ---------------------------------

            if c == ")":

                depth += 1

            elif c == "(":

                depth -= 1

            if depth != 0:
                continue

            # ---------------------------------
            # 演算子
            # ---------------------------------

            for op in operators:

                if text.startswith(
                    op,
                    i
                ):

                    # 単項マイナスを除外
                    if (
                        op == "-"
                        and i == 0
                    ):
                        continue

                    return i

        return -1