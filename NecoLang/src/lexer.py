# ==========================================
# Lexer
# NecoLang v0.1.0
# ==========================================


class Token:

    def __init__(self, line, command, args):

        self.line = line
        self.command = command
        self.args = args


    def __repr__(self):

        return f"Token({self.command}, {self.args})"



class Lexer:


    OPERATORS = [
        "+=",
        "-=",
        "*=",
        "/="
    ]


    def tokenize(self, lines):

        tokens = []


        for line_no, line in enumerate(lines, start=1):


            # ------------------------
            # 全角スペース対応
            # ------------------------

            line = line.replace(
                "　",
                " "
            )


            line = line.strip()



            # ------------------------
            # 空白
            # ------------------------

            if line == "":

                continue



            # ------------------------
            # コメント
            # ------------------------

            if line.startswith("#"):

                continue



            # ========================
            # IF
            # ========================

            if (
                line.startswith("もし ")
                and line.endswith("なら:")
            ):


                condition = line[3:-3].strip()


                tokens.append(
                    Token(
                        line_no,
                        "IF",
                        condition
                    )
                )


                continue



            # ========================
            # ELSE IF
            # ========================

            if (
                line.startswith("でなければもし ")
                and line.endswith("なら:")
            ):


                condition = line[8:-3].strip()


                tokens.append(
                    Token(
                        line_no,
                        "ELIF",
                        condition
                    )
                )


                continue



            # ========================
            # ELSE
            # ========================

            if line == "でなければ:":


                tokens.append(
                    Token(
                        line_no,
                        "ELSE",
                        None
                    )
                )


                continue



            # ========================
            # ブロック終了
            # ========================

            if line == "終了":


                tokens.append(
                    Token(
                        line_no,
                        "END",
                        None
                    )
                )


                continue



            # ========================
            # 表示
            # ========================

            if (
                line.startswith("表示(")
                and line.endswith(")")
            ):


                value = line[3:-1].strip()


                tokens.append(
                    Token(
                        line_no,
                        "PRINT",
                        value
                    )
                )


                continue



            # ========================
            # 変数
            # ========================

            if line.startswith("変数 "):


                code = line[3:].strip()


                if "=" not in code:


                    tokens.append(
                        Token(
                            line_no,
                            "ERROR",
                            line
                        )
                    )

                    continue



                name,value = code.split(
                    "=",
                    1
                )


                tokens.append(
                    Token(
                        line_no,
                        "VAR",
                        (
                            name.strip(),
                            value.strip()
                        )
                    )
                )


                continue



            # ========================
            # 定数
            # ========================

            if line.startswith("定数 "):


                code = line[3:].strip()


                if "=" in code:


                    name,value = code.split(
                        "=",
                        1
                    )


                    tokens.append(
                        Token(
                            line_no,
                            "CONST",
                            (
                                name.strip(),
                                value.strip()
                            )
                        )
                    )


                continue



            # ========================
            # 代入
            # += -= *= /=
            # ========================

            found = False


            for op in self.OPERATORS:


                if op in line:


                    name,value = line.split(
                        op,
                        1
                    )


                    tokens.append(
                        Token(
                            line_no,
                            "ASSIGN",
                            (
                                name.strip(),
                                op,
                                value.strip()
                            )
                        )
                    )


                    found = True

                    break



            if found:

                continue



            # ========================
            # 関数
            # ========================

            if line.startswith("関数 "):


                name = line[3:].strip()


                tokens.append(
                    Token(
                        line_no,
                        "FUNCTION",
                        name
                    )
                )


                continue



            # ========================
            # クラス
            # ========================

            if line.startswith("クラス "):


                name = line[3:].strip()


                tokens.append(
                    Token(
                        line_no,
                        "CLASS",
                        name
                    )
                )


                continue



            # ========================
            # 繰り返し
            # ========================

                        # ========================
            # 繰り返す,○○回:
            # ========================

            if (
                line.startswith("繰り返す,")
                and line.endswith("回:")
            ):

                count = line[5:-2].strip()

                tokens.append(
                    Token(
                        line_no,
                        "REPEAT",
                        count
                    )
                )

                continue


            # ========================
            # ずっと繰り返す
            # ========================

            if line == "ずっと繰り返す":

                tokens.append(
                    Token(
                        line_no,
                        "WHILE",
                        True
                    )
                )

                continue



            # ========================
            # ずっと繰り返す
            # ========================

            if line == "ずっと繰り返す":


                tokens.append(
                    Token(
                        line_no,
                        "WHILE",
                        True
                    )
                )


                continue



            # ========================
            # 入力
            # ========================

            if "入力(" in line:


                tokens.append(
                    Token(
                        line_no,
                        "INPUT",
                        line
                    )
                )


                continue



            # ========================
            # import
            # ========================

            if line.startswith("インポート "):


                tokens.append(
                    Token(
                        line_no,
                        "IMPORT",
                        line[6:].strip()
                    )
                )


                continue

            # ========================
            # 繰り返す,○○回:
            # ========================

            if (
              line.startswith("繰り返す,")
             and line.endswith("回:")
            ):

              count = line[5:-2].strip()

              tokens.append(
                   Token(
                        line_no,
                      "REPEAT",
                      count
                 )
             )

            continue



            # ========================
            # エラー
            # ========================

            tokens.append(
                Token(
                    line_no,
                    "ERROR",
                    line
                )
            )


        return tokens