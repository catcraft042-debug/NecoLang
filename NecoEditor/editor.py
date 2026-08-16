# editor.py Part1

from PyQt6.QtCore import Qt, QRect
from PyQt6.QtGui import (
    QColor,
    QTextFormat,
    QTextCursor,
    QTextOption,
    QFont,
)
from PyQt6.QtWidgets import (
    QPlainTextEdit,
    QTextEdit,
)

from linenumber import LineNumberArea
from highlighter import NecoHighlighter


class CodeEditor(QPlainTextEdit):

    def __init__(self):

        super().__init__()

        # -----------------------------
        # Font
        # -----------------------------

        font = QFont("Consolas", 12)
        font.setFixedPitch(True)

        self.setFont(font)

        self.setWordWrapMode(
            QTextOption.WrapMode.NoWrap
        )

        self.setTabStopDistance(
            self.fontMetrics().horizontalAdvance(" ") * 4
        )

        self.setCursorWidth(2)

        # -----------------------------
        # Line Number
        # -----------------------------

        self.line_number_area = LineNumberArea(self)

        self.blockCountChanged.connect(
            self.update_line_number_width
        )

        self.updateRequest.connect(
            self.update_line_number_area
        )

        self.cursorPositionChanged.connect(
            self.highlight_current_line
        )

        self.update_line_number_width()

        # -----------------------------
        # Syntax Highlight
        # -----------------------------

        self.highlighter = NecoHighlighter(
            self.document()
        )

        # -----------------------------
        # Current Line
        # -----------------------------

        self.highlight_current_line()

    # =====================================
    # Line Number Width
    # =====================================

    def line_number_area_width(self):

        digits = len(str(max(1, self.blockCount())))

        return (
            18
            + digits
            * self.fontMetrics().horizontalAdvance("9")
        )

    # =====================================

    def update_line_number_width(self):

        self.setViewportMargins(
            self.line_number_area_width(),
            0,
            0,
            0,
        )

    # =====================================

    def resizeEvent(self, event):

        super().resizeEvent(event)

        rect = self.contentsRect()

        self.line_number_area.setGeometry(
            QRect(
                rect.left(),
                rect.top(),
                self.line_number_area_width(),
                rect.height(),
            )
        )

    # =====================================

    def update_line_number_area(
        self,
        rect,
        dy,
    ):

        if dy:

            self.line_number_area.scroll(
                0,
                dy,
            )

        else:

            self.line_number_area.update(
                0,
                rect.y(),
                self.line_number_area.width(),
                rect.height(),
            )

        if rect.contains(
            self.viewport().rect()
        ):
            self.update_line_number_width()

    # =====================================

    def highlight_current_line(self):

        if self.isReadOnly():
            return

        selection = QTextEdit.ExtraSelection()

        selection.format.setBackground(
            QColor("#2A2D2E")
        )

        selection.format.setProperty(
            QTextFormat.Property.FullWidthSelection,
            True,
        )

        selection.cursor = self.textCursor()

        selection.cursor.clearSelection()

        self.setExtraSelections([selection])

    # editor.py Part2
# ↓ CodeEditorクラスの続きに追加

    # =====================================
    # Key Press
    # =====================================

    def keyPressEvent(self, event):

        text = event.text()

        # -------------------------
        # Tab -> Space x4
        # -------------------------

        if event.key() == Qt.Key.Key_Tab:

            self.insertPlainText("    ")
            return

        # -------------------------
        # Auto Bracket
        # -------------------------

        pairs = {
            "(": ")",
            "[": "]",
            "{": "}",
            '"': '"',
            "'": "'",
        }

        if text in pairs:

            cursor = self.textCursor()

            cursor.insertText(text + pairs[text])

            cursor.movePosition(
                QTextCursor.MoveOperation.Left
            )

            self.setTextCursor(cursor)

            return

        # -------------------------
        # Auto Indent
        # -------------------------

        if event.key() in (
            Qt.Key.Key_Return,
            Qt.Key.Key_Enter,
        ):

            cursor = self.textCursor()

            line = cursor.block().text()

            indent = ""

            for ch in line:

                if ch == " ":
                    indent += " "
                else:
                    break

            if line.rstrip().endswith("{"):
                indent += "    "

            super().keyPressEvent(event)

            self.insertPlainText(indent)

            return

        super().keyPressEvent(event)

    # =====================================
    # Mouse Wheel Zoom
    # =====================================

    def wheelEvent(self, event):

        if (
            event.modifiers()
            & Qt.KeyboardModifier.ControlModifier
        ):

            if event.angleDelta().y() > 0:
                self.zoomIn(1)
            else:
                self.zoomOut(1)

            event.accept()
            return

        super().wheelEvent(event)

    # =====================================
    # Toggle Comment
    # =====================================

    def toggle_comment(self):

        cursor = self.textCursor()

        if not cursor.hasSelection():

            cursor.select(
                QTextCursor.SelectionType.LineUnderCursor
            )

        text = cursor.selectedText()

        if text.lstrip().startswith("#"):

            index = text.find("#")

            if index != -1:

                text = (
                    text[:index]
                    + text[index + 1:]
                )

        else:

            text = "#" + text

        cursor.insertText(text)

    # =====================================
    # Duplicate Line
    # =====================================

    def duplicate_line(self):

        cursor = self.textCursor()

        cursor.select(
            QTextCursor.SelectionType.LineUnderCursor
        )

        text = cursor.selectedText()

        cursor.movePosition(
            QTextCursor.MoveOperation.EndOfLine
        )

        cursor.insertText("\n" + text)

    # =====================================
    # Delete Line
    # =====================================

    def delete_line(self):

        cursor = self.textCursor()

        cursor.select(
            QTextCursor.SelectionType.LineUnderCursor
        )

        cursor.removeSelectedText()

        cursor.deleteChar()

# mainwindow.py

