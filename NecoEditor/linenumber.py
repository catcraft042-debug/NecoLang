from PyQt6.QtCore import QSize, Qt
from PyQt6.QtGui import QColor, QPainter
from PyQt6.QtWidgets import QWidget


class LineNumberArea(QWidget):
    def __init__(self, editor):
        super().__init__(editor)
        self.editor = editor

    def sizeHint(self):
        return QSize(self.editor.line_number_area_width(), 0)

    def paintEvent(self, event):
        painter = QPainter(self)

        painter.fillRect(event.rect(), QColor("#252526"))

        block = self.editor.firstVisibleBlock()
        block_number = block.blockNumber()

        top = int(
            self.editor.blockBoundingGeometry(block)
            .translated(self.editor.contentOffset())
            .top()
        )

        bottom = top + int(self.editor.blockBoundingRect(block).height())

        while block.isValid() and top <= event.rect().bottom():

            if block.isVisible() and bottom >= event.rect().top():

                current = (
                    block_number
                    == self.editor.textCursor().blockNumber()
                )

                if current:
                    painter.setPen(QColor("#ffffff"))
                else:
                    painter.setPen(QColor("#858585"))

                painter.drawText(
    0,
    top,
    self.width() - 6,
    self.editor.fontMetrics().height(),
    Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter,
    str(block_number + 1),
)

            block = block.next()
            top = bottom
            bottom = top + int(
                self.editor.blockBoundingRect(block).height()
            )
            block_number += 1