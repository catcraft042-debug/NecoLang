# highlighter.py

from PyQt6.QtCore import QRegularExpression
from PyQt6.QtGui import (
    QColor,
    QTextCharFormat,
    QSyntaxHighlighter,
    QFont,
)


class Rule:
    def __init__(self, pattern, fmt):
        self.pattern = QRegularExpression(pattern)
        self.format = fmt


class NecoHighlighter(QSyntaxHighlighter):

    def __init__(self, document):
        super().__init__(document)

        self.rules = []

        # -------------------------
        # Keyword
        # -------------------------

        keyword = QTextCharFormat()
        keyword.setForeground(QColor("#569CD6"))
        keyword.setFontWeight(QFont.Weight.Bold)

        keywords = [
            "var",
            "const",
            "func",
            "class",
            "return",
            "if",
            "elif",
            "else",
            "while",
            "for",
            "break",
            "continue",
            "true",
            "false",
            "null",
            "import",
            "from",
            "as",
            "try",
            "catch",
            "finally",
            "throw",
            "print",
            "input",
        ]

        for word in keywords:
            self.rules.append(
                Rule(r"\b" + word + r"\b", keyword)
            )

        # -------------------------
        # Number
        # -------------------------

        number = QTextCharFormat()
        number.setForeground(QColor("#B5CEA8"))

        self.rules.append(
            Rule(r"\b[0-9]+(\.[0-9]+)?\b", number)
        )

        # -------------------------
        # String
        # -------------------------

        string = QTextCharFormat()
        string.setForeground(QColor("#CE9178"))

        self.rules.append(
            Rule(r'"[^"]*"', string)
        )

        self.rules.append(
            Rule(r"'[^']*'", string)
        )

        # -------------------------
        # Comment
        # -------------------------

        comment = QTextCharFormat()
        comment.setForeground(QColor("#6A9955"))
        comment.setFontItalic(True)

        self.rules.append(
            Rule(r"#.*", comment)
        )

        self.rules.append(
            Rule(r"//.*", comment)
        )

        # -------------------------
        # Function
        # -------------------------

        function = QTextCharFormat()
        function.setForeground(QColor("#DCDCAA"))

        self.rules.append(
            Rule(r"\b[A-Za-z_][A-Za-z0-9_]*(?=\()", function)
        )

        # -------------------------
        # Class
        # -------------------------

        classname = QTextCharFormat()
        classname.setForeground(QColor("#4EC9B0"))

        self.rules.append(
            Rule(r"\b[A-Z][A-Za-z0-9_]*\b", classname)
        )

        # -------------------------
        # Operator
        # -------------------------

        operator = QTextCharFormat()
        operator.setForeground(QColor("#D4D4D4"))

        operators = [
            r"\+",
            r"-",
            r"\*",
            r"/",
            r"%",
            r"=",
            r"==",
            r"!=",
            r">",
            r"<",
            r">=",
            r"<=",
            r"\+=",
            r"-=",
            r"\*=",
            r"/=",
            r"&&",
            r"\|\|",
            r"!",
        ]

        for op in operators:
            self.rules.append(
                Rule(op, operator)
            )

        # -------------------------
        # Brackets
        # -------------------------

        bracket = QTextCharFormat()
        bracket.setForeground(QColor("#FFD700"))

        brackets = [
            r"\(",
            r"\)",
            r"\[",
            r"\]",
            r"\{",
            r"\}",
        ]

        for b in brackets:
            self.rules.append(
                Rule(b, bracket)
            )

    # =================================

    def highlightBlock(self, text):

        for rule in self.rules:

            iterator = rule.pattern.globalMatch(text)

            while iterator.hasNext():

                match = iterator.next()

                self.setFormat(
                    match.capturedStart(),
                    match.capturedLength(),
                    rule.format,
                )