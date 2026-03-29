import sys
import gc

from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, 
QVBoxLayout, QComboBox, QLabel) 

class Lab5Window(QMainWindow):
    
    def __init__(self): 
        super().__init__() 
        self.setWindowTitle("Lab 5: Port Configuration") 
        container = QWidget() 
        self.setCentralWidget(container) 
        layout = QVBoxLayout(container) 
        layout.addWidget(QLabel("Select Communication Port:")) 
        self.cb_ports = QComboBox() 
        self.cb_ports.addItems(["COM 1", "COM 2", "Ethernet", "Wi-Fi"]) 
        layout.addWidget(self.cb_ports) 
        self.lbl_info = QLabel("Connection: COM 1") 
        layout.addWidget(self.lbl_info) 
        self.cb_ports.currentTextChanged.connect(self.port_selected)
        
    def port_selected(self, text): 
        self.lbl_info.setText(f"Connection: {text}") 

if __name__ == "__main__":
    gc.collect()
    app = QApplication(sys.argv)
    window = Lab5Window()
    window.show()
    sys.exit(app.exec())