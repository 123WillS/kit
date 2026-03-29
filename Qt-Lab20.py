import sys 
import gc 
import random

from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
QTableWidget, QTableWidgetItem, QLabel, QStatusBar) 
from PyQt6.QtCore import QTimer, Qt 
from PyQt6.QtGui import QShortcut, QKeySequence

class FinalDashboard(QMainWindow):
        
    def __init__(self): 
        gc.collect() 
        super().__init__() 
        self.setWindowTitle("Lab 20: Enterprise Dashboard v1.0") 
        self.resize(800, 500) 
        self.central = QWidget() 
        self.setCentralWidget(self.central) 
        self.main_layout = QVBoxLayout(self.central) 
        self.header = QLabel("NETWORK MONITORING SYSTEM") 
        self.header.setStyleSheet( 
        "font-size: 22px; font-weight: bold; " 
        "color: #0078d7; margin-bottom: 10px;" 
        ) 
        self.main_layout.addWidget(self.header) 
        self.table = QTableWidget(5, 3) 
        self.table.setHorizontalHeaderLabels( 
        ["Node ID", "Status", "Latency (ms)"] 
        ) 
        self.table.horizontalHeader().setStretchLastSection(True) 
        self.main_layout.addWidget(self.table) 
        for i in range(5): 
            self.table.setItem(i, 0, QTableWidgetItem(f"SERVER-0{i+1}")) 
            self.table.setItem(i, 1, QTableWidgetItem("Online")) 
            self.update_timer = QTimer(self) 
            self.update_timer.timeout.connect(self.refresh_metrics) 
            self.update_timer.start(2000) 
            self.setStatusBar(QStatusBar(self)) 
            self.statusBar().showMessage( 
            "Monitoring active... Press 'Q' to shutdown." 
            ) 
            QShortcut(QKeySequence("Q"), self).activated.connect(self.close) 
    def refresh_metrics(self): 
        for i in range(5): 
            latency = random.randint(10, 150) 
            self.table.setItem(i, 2, QTableWidgetItem(f"{latency} ms")) 
            if latency > 100: 
                self.table.item(i, 2).setForeground(Qt.GlobalColor.red) 
            else: 
                self.table.item(i, 2).setForeground(Qt.GlobalColor.darkGreen)
        
if __name__ == "__main__":
    gc.collect()
    app = QApplication(sys.argv)
    window = FinalDashboard()
    window.show()
    sys.exit(app.exec())
