import sys
import gc

from PyQt6.QtWidgets import (QApplication, QMainWindow, QLabel, 
QVBoxLayout, QWidget) 
from PyQt6.QtGui import QPixmap 
from PyQt6.QtCore import Qt 

class Lab13Window(QMainWindow): 

    def __init__(self): 
        super().__init__() 
        self.setWindowTitle("Lab 13: Image Processing") 
        container = QWidget() 
        self.setCentralWidget(container) 
        layout = QVBoxLayout(container) 
        self.img_label = QLabel("Loading Image...") 
        self.img_label.setAlignment(Qt.AlignmentFlag.AlignCenter) 
        layout.addWidget(self.img_label) 
        pixmap = QPixmap("logo.png") 
        if not pixmap.isNull(): 
            scaled_pixmap = pixmap.scaled( 
            300, 300, 
            Qt.AspectRatioMode.KeepAspectRatio 
            ) 
            self.img_label.setPixmap(scaled_pixmap) 
        else:
            self.img_label.setText("Image Not Found!")
            
if __name__ == "__main__":
    gc.collect()
    app = QApplication(sys.argv)
    window = Lab13Window()
    window.show()
    sys.exit(app.exec())
