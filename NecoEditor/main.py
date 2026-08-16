import sys

from PyQt6.QtWidgets import QApplication

from mainwindow import MainWindow


def main():

    app = QApplication(sys.argv)

    window = MainWindow()

    # .necoファイルが指定されて起動された場合
    if len(sys.argv) > 1:

        file_path = sys.argv[1]

        if file_path.lower().endswith(".neco"):
            window.open_file_path(file_path)

    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()