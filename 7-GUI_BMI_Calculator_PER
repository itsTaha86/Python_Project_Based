# imports and global variables
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton
from PyQt6.QtCore import QSize, Qt
import sys

app = QApplication(sys.argv)


# logics
def calculate_and_result():
    
    weight = float(weight_entry.text())
    height = float(height_entry.text())
    bmi = weight // (height**2)
    
    situation = None
    if bmi < 18.5:
        situation = "کمبود وزن"
    elif 18.5 <= bmi < 25:
        situation = "متعادل"
    elif 25 <= bmi < 30:
        situation = "اضافه وزن"
    elif 30 <= bmi < 35:
        situation = "چاق"
    else:
        situation = "بسیار چاق"

    result_label.setText(f"شاخص توده بدنی شما {bmi} است\nوضعیت: {situation}")


# ui design
widget = QWidget()
layout = QVBoxLayout()

window = QMainWindow()
window.setWindowTitle("محاسبه‌گر شاخص توده بدنی")
window.setMinimumSize(QSize(600, 400))
window.setMaximumSize(QSize(800, 600))

height_label = QLabel("لطفا مقدار وزن خود را به کیلوگرم وارد کنید:")
height_entry = QLineEdit()
weight_label = QLabel("لطفا مقدار قد خود را به متر وارد کنید:")
weight_entry = QLineEdit()
calculate_button = QPushButton(text="محابسه")
calculate_button.clicked.connect(calculate_and_result)
result_label = QLabel("نتیجه:")

layout.addWidget(height_label)
layout.addWidget(height_entry)
layout.addWidget(weight_label)
layout.addWidget(weight_entry)
layout.addWidget(calculate_button)
layout.addWidget(result_label)



widget.setLayout(layout)
window.setCentralWidget(widget)
window.show()

# running the app

app.exec()