import sys
import gc
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QLabel, QLineEdit)

class Lab2Window(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Lab 2: User Input Form")
        self.main_container = QWidget()
        self.setCentralWidget(self.main_container)
        self.layout = QVBoxLayout()
        self.main_container.setLayout(self.layout)
        self.lbl_instruction = QLabel("Enter Full Name:")
        self.layout.addWidget(self.lbl_instruction)
        self.txt_input = QLineEdit()
        self.txt_input.setPlaceholderText("e.g. John Doe")
        self.layout.addWidget(self.txt_input)
        self.lbl_output = QLabel("Input will appear here...")
        self.layout.addWidget(self.lbl_output)
        self.txt_input.textChanged.connect(self.update_label)
    def update_label(self, current_text):
        self.lbl_output.setText(f"System registered: {current_text}")

if __name__ == "__main__":
    gc.collect()
    app = QApplication(sys.argv)
    window = Lab2Window()
    window.show()
    sys.exit(app.exec())
