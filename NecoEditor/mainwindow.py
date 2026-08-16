# mainwindow.py

import os
import sys
import subprocess


from PyQt6.QtCore import Qt
from PyQt6.QtGui import QAction, QKeySequence
from PyQt6.QtWidgets import (
    QFileDialog,
    QMainWindow,
    QPlainTextEdit,
    QSplitter,
    QStatusBar,
    QToolBar,
)

from editor import CodeEditor
from search_dialog import SearchDialog
from theme import EDITOR_STYLE


NECO_INTERPRETER = r"C:\unco\デスクトップ\NecoLang\NecoLang\neco.py"


class MainWindow(QMainWindow):
        # ==================================================
    # 指定されたファイルを開く
    # ==================================================

    def open_file_path(self, path):

        if not path:
            return

        try:

            with open(
                path,
                "r",
                encoding="utf-8"
            ) as file:

                content = file.read()

            self.editor.setPlainText(
                content
            )

            self.current_file = path

            self.setWindowTitle(
                f"NecoStudio - {os.path.basename(path)}"
            )

            self.terminal.appendPlainText(
                f"Opened: {path}"
            )

        except Exception as error:

            self.terminal.appendPlainText(
                f"ERROR: {error}"
            )



    def __init__(self):
        super().__init__()

        self.current_file = None

        self.setWindowTitle("NecoStudio")
        self.resize(1280, 800)
        self.setStyleSheet(EDITOR_STYLE)

        # ==========================================
        # Editor
        # ==========================================

        self.editor = CodeEditor()

        # ==========================================
        # Terminal
        # ==========================================

        self.terminal = QPlainTextEdit()
        self.terminal.setReadOnly(True)
        self.terminal.setMaximumHeight(240)

        self.terminal.setPlaceholderText(
            "NecoStudio Terminal"
        )

        # ==========================================
        # Splitter
        # ==========================================

        splitter = QSplitter(
            Qt.Orientation.Vertical
        )

        splitter.addWidget(self.editor)
        splitter.addWidget(self.terminal)

        splitter.setStretchFactor(0, 8)
        splitter.setStretchFactor(1, 2)

        self.setCentralWidget(splitter)

        # ==========================================
        # Status Bar
        # ==========================================

        self.status = QStatusBar()

        self.setStatusBar(self.status)

        self.editor.cursorPositionChanged.connect(
            self.update_status
        )

        self.update_status()

        # ==========================================
        # Toolbar
        # ==========================================

        self.create_toolbar()

        # ==========================================
        # Menu
        # ==========================================

        self.create_menu()

    # ==================================================
    # Toolbar
    # ==================================================

    def create_toolbar(self):

        toolbar = QToolBar("Run")

        toolbar.setMovable(False)

        self.addToolBar(toolbar)

        run_action = QAction(
            "▶ 実行",
            self
        )

        run_action.setShortcut(
            QKeySequence("Ctrl+F5")
        )

        run_action.setToolTip(
            "NecoLangを実行します"
        )

        run_action.triggered.connect(
            self.run_program
        )

        toolbar.addAction(run_action)

    # ==================================================
    # Menu
    # ==================================================

    def create_menu(self):

        menu = self.menuBar()

        # ----------------------------------------------
        # File
        # ----------------------------------------------

        file_menu = menu.addMenu("File")

        new_action = QAction(
            "New",
            self
        )

        open_action = QAction(
            "Open",
            self
        )

        save_action = QAction(
            "Save",
            self
        )

        save_as_action = QAction(
            "Save As",
            self
        )

        new_action.setShortcut(
            QKeySequence.StandardKey.New
        )

        open_action.setShortcut(
            QKeySequence.StandardKey.Open
        )

        save_action.setShortcut(
            QKeySequence.StandardKey.Save
        )

        save_as_action.setShortcut(
            QKeySequence.StandardKey.SaveAs
        )

        new_action.triggered.connect(
            self.new_file
        )

        open_action.triggered.connect(
            self.open_file
        )

        save_action.triggered.connect(
            self.save_file
        )

        save_as_action.triggered.connect(
            self.save_file_as
        )

        file_menu.addAction(new_action)
        file_menu.addAction(open_action)

        file_menu.addSeparator()

        file_menu.addAction(save_action)
        file_menu.addAction(save_as_action)

        # ----------------------------------------------
        # Edit
        # ----------------------------------------------

        edit_menu = menu.addMenu("Edit")

        search_action = QAction(
            "検索",
            self
        )

        search_action.setShortcut(
            QKeySequence("Ctrl+F")
        )

        search_action.triggered.connect(
            self.open_search
        )

        edit_menu.addAction(
            search_action
        )

        # ----------------------------------------------
        # Run
        # ----------------------------------------------

        run_menu = menu.addMenu("Run")

        run_action = QAction(
            "▶ NecoLangを実行",
            self
        )

        run_action.setShortcut(
            QKeySequence("Ctrl+F5")
        )

        run_action.triggered.connect(
            self.run_program
        )

        run_menu.addAction(
            run_action
        )

    # ==================================================
    # Status
    # ==================================================

    def update_status(self):

        cursor = self.editor.textCursor()

        line = cursor.blockNumber() + 1
        column = cursor.columnNumber() + 1

        self.status.showMessage(
            f"Ln {line}, Col {column}"
        )

    # ==================================================
    # New
    # ==================================================

    def new_file(self):

        self.editor.clear()

        self.current_file = None

        self.setWindowTitle(
            "NecoStudio"
        )

        self.terminal.clear()

    # ==================================================
    # Open
    # ==================================================

    def open_file(self):

        path, _ = QFileDialog.getOpenFileName(
            self,
            "Open",
            "",
            "NecoLang (*.neco);;All Files (*)"
        )

        if not path:
            return

        try:

            with open(
                path,
                "r",
                encoding="utf-8"
            ) as file:

                content = file.read()

            self.editor.setPlainText(
                content
            )

            self.current_file = path

            self.setWindowTitle(
                f"NecoStudio - "
                f"{os.path.basename(path)}"
            )

            self.terminal.appendPlainText(
                f"Opened: {path}"
            )

        except Exception as error:

            self.terminal.appendPlainText(
                f"ERROR: {error}"
            )

    # ==================================================
    # Save
    # ==================================================

    def save_file(self):

        if self.current_file is None:

            return self.save_file_as()

        try:

            with open(
                self.current_file,
                "w",
                encoding="utf-8"
            ) as file:

                file.write(
                    self.editor.toPlainText()
                )

            self.terminal.appendPlainText(
                f"Saved: {self.current_file}"
            )

            return True

        except Exception as error:

            self.terminal.appendPlainText(
                f"ERROR: {error}"
            )

            return False

    # ==================================================
    # Save As
    # ==================================================

    def save_file_as(self):

        path, _ = QFileDialog.getSaveFileName(
            self,
            "Save",
            "",
            "NecoLang (*.neco);;All Files (*)"
        )

        if not path:
            return False

        if not path.lower().endswith(
            ".neco"
        ):
            path += ".neco"

        try:

            with open(
                path,
                "w",
                encoding="utf-8"
            ) as file:

                file.write(
                    self.editor.toPlainText()
                )

            self.current_file = path

            self.setWindowTitle(
                f"NecoStudio - "
                f"{os.path.basename(path)}"
            )

            self.terminal.appendPlainText(
                f"Saved: {path}"
            )

            return True

        except Exception as error:

            self.terminal.appendPlainText(
                f"ERROR: {error}"
            )

            return False

    # ==================================================
    # Search
    # ==================================================

    def open_search(self):

        dialog = SearchDialog(
            self.editor,
            self
        )

        dialog.exec()

    # ==================================================
    # Run NecoLang
    # ==================================================

        # ==================================================
    # Run NecoLang
    # ==================================================

    def run_program(self):

        self.terminal.clear()

        self.terminal.appendPlainText(
            "=== NecoLang ==="
        )

        # ----------------------------------------------
        # Interpreter
        # ----------------------------------------------

        if not os.path.isfile(NECO_INTERPRETER):

            self.terminal.appendPlainText(
                "ERROR: neco.py が見つかりません。"
            )

            self.terminal.appendPlainText(
                NECO_INTERPRETER
            )

            return

        # ----------------------------------------------
        # Save
        # ----------------------------------------------

        if self.current_file is None:

            if not self.save_file_as():

                self.terminal.appendPlainText(
                    "実行をキャンセルしました。"
                )

                return

        else:

            if not self.save_file():

                return

        # ----------------------------------------------
        # Python executable
        # ----------------------------------------------

        python_exe = sys.executable

        # PyInstallerでexe化された場合、
        # sys.executableはNecoStudio.exeになるため、
        # WindowsのPython Launcherを使用する
        if python_exe.lower().endswith(
            "NecoStudio.exe".lower()
        ):

            python_command = "py"

        else:

            python_command = python_exe

        # ----------------------------------------------
        # Command
        # ----------------------------------------------

        command = [
            python_command,
            NECO_INTERPRETER,
            self.current_file,
        ]

        self.terminal.appendPlainText(
            "> "
            + " ".join(
                f'"{x}"' if " " in x else x
                for x in command
            )
        )

        self.terminal.appendPlainText("")

        # ----------------------------------------------
        # Environment
        # ----------------------------------------------

        env = os.environ.copy()

        env["PYTHONIOENCODING"] = "utf-8"
        env["PYTHONUTF8"] = "1"

        # ----------------------------------------------
        # Run
        # ----------------------------------------------

        try:

            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                cwd=os.path.dirname(
                    NECO_INTERPRETER
                ),
                env=env,
                creationflags=subprocess.CREATE_NO_WINDOW,
            )

            # ------------------------------------------
            # stdout
            # ------------------------------------------

            if result.stdout:

                self.terminal.appendPlainText(
                    result.stdout.rstrip()
                )

            # ------------------------------------------
            # stderr
            # ------------------------------------------

            if result.stderr:

                self.terminal.appendPlainText(
                    ""
                )

                self.terminal.appendPlainText(
                    "=== ERROR ==="
                )

                self.terminal.appendPlainText(
                    result.stderr.rstrip()
                )

            # ------------------------------------------
            # Exit code
            # ------------------------------------------

            self.terminal.appendPlainText(
                ""
            )

            self.terminal.appendPlainText(
                f"Process finished with exit code "
                f"{result.returncode}."
            )

        except Exception as error:

            self.terminal.appendPlainText(
                "=== ERROR ==="
            )

            self.terminal.appendPlainText(
                str(error)
            )