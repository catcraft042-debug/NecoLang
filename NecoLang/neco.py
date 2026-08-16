# ==========================================
# NecoLang
# Main
# ==========================================

import sys

from src.lexer import Lexer
from src.parser import Parser
from src.interpreter import Interpreter


def main():

    if len(sys.argv) < 2:
        print("使い方: py neco.py <file.neco>")
        return

    filename = sys.argv[1]

    # ==============================
    # ファイル読み込み
    # ==============================

    try:

        with open(
            filename,
            "r",
            encoding="utf-8"
        ) as file:

            lines = file.readlines()

    except FileNotFoundError:

        print(
            f"ファイルが見つかりません: {filename}"
        )

        return

    except Exception as error:

        print(
            f"ファイル読み込みエラー: {error}"
        )

        return

    # ==============================
    # Lexer
    # ==============================

    try:

        lexer = Lexer()

        tokens = lexer.tokenize(
            lines
        )

    except Exception as error:

        print("=== LEXER ERROR ===")
        print(error)

        return

    # ==============================
    # Parser
    # ==============================

    try:

        parser = Parser()

        ast = parser.parse(
            tokens
        )

    except Exception as error:

        print("=== PARSER ERROR ===")
        print(error)

        return

    # ==============================
    # Interpreter
    # ==============================

    try:

        interpreter = Interpreter()

        interpreter.execute(
            ast
        )

    except Exception as error:

        print("=== RUNTIME ERROR ===")
        print(error)

        return


if __name__ == "__main__":

    main()