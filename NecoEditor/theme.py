# theme.py

EDITOR_STYLE = """
QMainWindow {
    background: #1e1e1e;
}

QPlainTextEdit {
    background: #1e1e1e;
    color: #d4d4d4;
    border: none;
    selection-background-color: #264f78;
    selection-color: white;
    padding: 4px;
    font-family: Consolas;
    font-size: 12pt;
}

QMenuBar {
    background: #2d2d30;
    color: #cccccc;
}

QMenuBar::item {
    background: transparent;
    padding: 4px 10px;
}

QMenuBar::item:selected {
    background: #3e3e42;
}

QMenu {
    background: #252526;
    color: #cccccc;
    border: 1px solid #3c3c3c;
}

QMenu::item {
    padding: 6px 28px;
}

QMenu::item:selected {
    background: #094771;
}

QStatusBar {
    background: #007acc;
    color: white;
}

QScrollBar:vertical {
    background: #1e1e1e;
    width: 14px;
    border: none;
}

QScrollBar::handle:vertical {
    background: #424242;
    min-height: 30px;
    border-radius: 4px;
}

QScrollBar::handle:vertical:hover {
    background: #5a5a5a;
}

QScrollBar::add-line:vertical,
QScrollBar::sub-line:vertical {
    height: 0px;
}

QScrollBar::add-page:vertical,
QScrollBar::sub-page:vertical {
    background: none;
}

QScrollBar:horizontal {
    background: #1e1e1e;
    height: 14px;
    border: none;
}

QScrollBar::handle:horizontal {
    background: #424242;
    min-width: 30px;
    border-radius: 4px;
}

QScrollBar::handle:horizontal:hover {
    background: #5a5a5a;
}

QScrollBar::add-line:horizontal,
QScrollBar::sub-line:horizontal {
    width: 0px;
}

QScrollBar::add-page:horizontal,
QScrollBar::sub-page:horizontal {
    background: none;
}

QTabWidget::pane {
    border: none;
    background: #1e1e1e;
}

QTabBar::tab {
    background: #2d2d30;
    color: #cccccc;
    padding: 8px 16px;
    border: none;
}

QTabBar::tab:selected {
    background: #1e1e1e;
    color: white;
}

QTabBar::tab:hover {
    background: #37373d;
}

QToolTip {
    background: #252526;
    color: white;
    border: 1px solid #3c3c3c;
}
"""