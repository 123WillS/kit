import sys
import gc

from PyQt6.QtWidgets import (QApplication, QMainWindow, QTableWidget, 
QTableWidgetItem, QVBoxLayout, QWidget) 

class Lab12Window(QMainWindow): 

    def __init__(self): 
        super().__init__() 
        self.setWindowTitle("Lab 12: Business Data Grid") 
        self.resize(500, 300) 
        container = QWidget() 
        self.setCentralWidget(container) 
        layout = QVBoxLayout(container) 
        self.table = QTableWidget() 
        self.table.setRowCount(3) 
        self.table.setColumnCount(2) 
        self.table.setHorizontalHeaderLabels(["Item Name", "Stock Quantity"]) 
        self.table.setItem(0, 0, QTableWidgetItem("Laptop")) 
        self.table.setItem(0, 1, QTableWidgetItem("15")) 
        self.table.setItem(1, 0, QTableWidgetItem("Mouse")) 
        self.table.setItem(1, 1, QTableWidgetItem("120")) 
        self.table.horizontalHeader().setStretchLastSection(True) 
        layout.addWidget(self.table) 

if __name__ == "__main__":
    gc.collect()
    app = QApplication(sys.argv)
    window = Lab12Window()
    window.show()
    sys.exit(app.exec())