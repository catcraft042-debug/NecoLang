# search_dialog.py

from PyQt6.QtGui import QTextCursor
from PyQt6.QtWidgets import (
    QDialog,
    QGridLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QMessageBox,
)


class SearchDialog(QDialog):

    def __init__(self, editor, parent=None):
        super().__init__(parent)

        self.editor = editor

        self.setWindowTitle("検索 / 置換")
        self.setFixedWidth(500)

        layout = QGridLayout(self)

        layout.addWidget(QLabel("検索"), 0, 0)
        layout.addWidget(QLabel("置換"), 1, 0)

        self.find_edit = QLineEdit()
        self.replace_edit = QLineEdit()

        layout.addWidget(self.find_edit, 0, 1, 1, 4)
        layout.addWidget(self.replace_edit, 1, 1, 1, 4)

        self.find_btn = QPushButton("検索")
        self.next_btn = QPushButton("次へ")
        self.replace_btn = QPushButton("置換")
        self.replace_all_btn = QPushButton("すべて置換")

        layout.addWidget(self.find_btn, 2, 1)
        layout.addWidget(self.next_btn, 2, 2)
        layout.addWidget(self.replace_btn, 2, 3)
        layout.addWidget(self.replace_all_btn, 2, 4)

        self.find_btn.clicked.connect(self.find_text)
        self.next_btn.clicked.connect(self.find_text)
        self.replace_btn.clicked.connect(self.replace)
        self.replace_all_btn.clicked.connect(self.replace_all)

        self.find_edit.returnPressed.connect(self.find_text)

    def find_text(self):

        text = self.find_edit.text()

        if not text:
            return

        if not self.editor.find(text):

            cursor = self.editor.textCursor()
            cursor.movePosition(QTextCursor.MoveOperation.Start)
            self.editor.setTextCursor(cursor)

            if not self.editor.find(text):
                QMessageBox.information(
                    self,
                    "検索",
                    "見つかりませんでした。"
                )

    def replace(self):

        cursor = self.editor.textCursor()

        if cursor.hasSelection():

            cursor.insertText(
                self.replace_edit.text()
            )

        self.find_text()

    def replace_all(self):

        find = self.find_edit.text()

        if not find:
            return

        replace = self.replace_edit.text()

        text = self.editor.toPlainText()

        count = text.count(find)

        text = text.replace(find, replace)

        self.editor.setPlainText(text)

        QMessageBox.information(
            self,
            "置換",
            f"{count} 件置換しました。"
        )