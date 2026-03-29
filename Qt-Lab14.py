import sys 
import time
import gc

from PyQt6.QtWidgets import (QApplication, QMainWindow, QPushButton, 
QVBoxLayout, QWidget, QLabel) 
from PyQt6.QtCore import QThread, pyqtSignal
class HeavyWorker(QThread): 
    progress_signal = pyqtSignal(int) 
    def run(self): 
        for i in range(1, 101): 
            time.sleep(0.05) # Simulates a heavy task 
        self.progress_signal.emit(i) 
class Lab14Window(QMainWindow): 
    def __init__(self): 
        super().__init__() 
        self.setWindowTitle("Lab 14: Multithreading (No Freezing)") 
        container = QWidget() 
        self.setCentralWidget(container) 
        layout = QVBoxLayout(container) 
        self.lbl_status = QLabel("Thread Idle") 
        layout.addWidget(self.lbl_status) 
        self.btn_start = QPushButton("Start Background Task") 
        self.btn_start.clicked.connect(self.run_background_task) 
        layout.addWidget(self.btn_start) 
    def run_background_task(self): 
        self.worker = HeavyWorker() 
        self.worker.progress_signal.connect(self.update_ui) 
        self.worker.start() 
        self.btn_start.setEnabled(False) 
    def update_ui(self, value): 
        self.lbl_status.setText(f"Task Progress: {value}%") 
        if value == 100: 
            self.lbl_status.setText("Task Complete!") 
            self.btn_start.setEnabled(True) 

if __name__ == "__main__":
    gc.collect()
    app = QApplication(sys.argv)
    window = Lab14Window()
    window.show()
    sys.exit(app.exec())