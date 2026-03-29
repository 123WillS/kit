import sys 
import gc

from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, 
QGridLayout, QLabel, QLineEdit, QPushButton) 

class Lab7Window(QMainWindow): 
    
    def __init__(self):
        super().__init__() 
        self.setWindowTitle("Lab 7: Grid Registration") 
        container = QWidget() 
        self.setCentralWidget(container) 
        self.grid = QGridLayout(container) 
        self.grid.addWidget(QLabel("Full Name:"), 0, 0) 
        self.grid.addWidget(QLineEdit(), 0, 1) 
        self.grid.addWidget(QLabel("Email Address:"), 1, 0) 
        self.grid.addWidget(QLineEdit(), 1, 1) 
        self.grid.addWidget(QLabel("Password:"), 2, 0) 
        pwd_input = QLineEdit() 
        pwd_input.setEchoMode(QLineEdit.EchoMode.Password) 
        self.grid.addWidget(pwd_input, 2, 1) 
        self.btn_submit = QPushButton("Create Account") 
        self.grid.addWidget(self.btn_submit, 3, 0, 1, 2) 

if __name__ == "__main__":
    gc.collect()
    app = QApplication(sys.argv)
    window = Lab7Window()
    window.show()
    sys.exit(app.exec())