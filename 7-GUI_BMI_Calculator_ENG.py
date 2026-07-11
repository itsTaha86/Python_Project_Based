# imports and global variables
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton
from PyQt6.QtCore import QSize, Qt
import sys

app = QApplication(sys.argv)


# logics
def calculate_and_result():
    
    weight = float(weight_entry.text())
    height = float(height_entry.text())
    bmi = weight // ((height/100)**2)
    
    situation = None
    if bmi < 18.5:
        situation = "Under weight"
    elif 18.5 <= bmi < 25:
        situation = "Normal"
    elif 25 <= bmi < 30:
        situation = "Over weight"
    elif 30 <= bmi < 35:
        situation = "Obese"
    else:
        situation = "Extreamly obese"

    result_label.setText(f"You're bmi is {bmi} and you are {situation}")


# ui design
widget = QWidget()
layout = QVBoxLayout()

window = QMainWindow()
window.setWindowTitle("BMI Calculator")
window.setMinimumSize(QSize(600, 400))
window.setMaximumSize(QSize(800, 600))

height_label = QLabel("Enter your height (cm) : ")
height_entry = QLineEdit()
weight_label = QLabel("Enter your weight (kg): ")
weight_entry = QLineEdit()
calculate_button = QPushButton(text="Calculate")
calculate_button.clicked.connect(calculate_and_result)
result_label = QLabel("Result: ")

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