#imports
import sys
from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import (
    QLineEdit, QApplication, QMainWindow, QListWidget, QTextEdit,
    QPushButton, QVBoxLayout, QHBoxLayout, QWidget, QLabel, QMessageBox
)
import uuid

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Noted!")

        self.setMinimumSize(QSize(800,600))

        right_widget = QListWidget()
        right_widget.addItems(["One", "Two"])
        #right_widget.setItemAlignment(
        #    Qt.AlignmentFlag.AlignRight
        #)

        left_widget = QListWidget()
        left_widget.addItems(["One", "Two"])
        left_widget.setItemAlignment(
            Qt.AlignmentFlag.AlignLeft
        )

        self.setLayout(QVBoxLayout(right_widget))


#Run
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    app.exec()

