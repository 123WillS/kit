import sys
import gc

from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, 
QVBoxLayout, QSpinBox, QSlider, QLabel)
from PyQt6.QtCore import Qt

class Lab6Window(QMainWindow):
    def __init__(self): 
        super().__init__() 
        self.setWindowTitle("Lab 6: Calibration Tool") 
        container = QWidget() 
        self.setCentralWidget(container) 
        layout = QVBoxLayout(container) 
        layout.addWidget(QLabel("System Sensitivity (0-100):")) 
        self.spin = QSpinBox() 
        self.spin.setRange(0, 100) 
        self.spin.setSuffix(" %") 
        layout.addWidget(self.spin) 
        self.slider = QSlider(Qt.Orientation.Horizontal) 
        self.slider.setRange(0, 100) 
        layout.addWidget(self.slider) 
        # Two-way sync 
        self.spin.valueChanged.connect(self.slider.setValue) 
        self.slider.valueChanged.connect(self.spin.setValue) 


if __name__ == "__main__":
    gc.collect()
    app = QApplication(sys.argv)
    window = Lab6Window()
    window.show()
    sys.exit(app.exec())