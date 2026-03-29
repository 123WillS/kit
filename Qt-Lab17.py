import sys 
import gc 

from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, 
QVBoxLayout, QPushButton, QLabel) 
from PyQt6.QtGui import QShortcut, QKeySequence 

class Lab17Window(QMainWindow): 
    def __init__(self): 
        gc.collect() 
        super().__init__() 
        self.setWindowTitle("Lab 17: Professional QSS Styling") 
        self.resize(400, 300) 
        container = QWidget() 
        self.setCentralWidget(container) 
        layout = QVBoxLayout(container) 
        self.lbl = QLabel("Commercial Style Sheet Example") 
        self.btn = QPushButton("Action Button") 
        layout.addWidget(self.lbl) 
        layout.addWidget(self.btn) 
        self.setStyleSheet(""" 
        QMainWindow { 
        background-color: #1e1e1e; 
        } 
        QLabel { 
        color: #ffffff; 
        font-size: 18px; 
        font-weight: bold; 
        padding: 10px; 
        } 
        QPushButton { 
        background-color: #0078d7; 
        color: white; 
        border-radius: 8px; 
        padding: 12px; 
        font-size: 14px; 
        } 
        QPushButton:hover { 
        background-color: #005a9e; 
        } 
        QPushButton:pressed { 
        background-color: #4799d6; 
        } 
        """) 
        QShortcut(QKeySequence("Q"), self).activated.connect(self.close)
        
if __name__ == "__main__":
    gc.collect()
    app = QApplication(sys.argv)
    window = Lab17Window()
    window.show()
    sys.exit(app.exec())
