import sys 
import gc

from PyQt6.QtWidgets import (QApplication, QMainWindow, QTabWidget, 
QWidget, QVBoxLayout, QLabel) 

class Lab10Window(QMainWindow): 

    def __init__(self): 
        super().__init__() 
        self.setWindowTitle("Lab 10: Tabbed Interface") 
        self.tabs = QTabWidget() 
        self.setCentralWidget(self.tabs) 
        self.page1 = QWidget() 
        p1_layout = QVBoxLayout() 
        p1_layout.addWidget(QLabel("This is the main dashboard.")) 
        self.page1.setLayout(p1_layout) 
        self.page2 = QWidget() 
        p2_layout = QVBoxLayout() 
        p2_layout.addWidget(QLabel("This contains advanced logic tools.")) 
        self.page2.setLayout(p2_layout) 
        self.tabs.addTab(self.page1, "Home") 
        self.tabs.addTab(self.page2, "Settings") 

if __name__ == "__main__":
    gc.collect()
    app = QApplication(sys.argv)
    window = Lab10Window()
    window.show()
    sys.exit(app.exec())
