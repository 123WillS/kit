import sys 
import gc

from PyQt6.QtWidgets import QApplication, QMainWindow, QLabel 
from PyQt6.QtCore import QTimer, QDateTime, Qt 

class Lab15Window(QMainWindow): 
    def __init__(self): 
        super().__init__() 
        gc.collect() 
        self.setWindowTitle("Lab 15: Real-time Timer") 
        self.resize(400, 200) 
        self.clock_label = QLabel("Initializing...", self) 
        self.clock_label.setAlignment(Qt.AlignmentFlag.AlignCenter) 
        self.clock_label.setStyleSheet( 
        "font-size: 20px; font-family: 'Courier New';" 
        ) 
        self.setCentralWidget(self.clock_label) 
        self.timer = QTimer(self) 
        self.timer.timeout.connect(self.show_time) 
        self.timer.start(1000) 
        self.show_time() # Immediate first tick 
    def show_time(self): 
        current_time = QDateTime.currentDateTime().toString("hh:mm:ss AP") 
        self.clock_label.setText(f"System Time:\n{current_time}") 
    def closeEvent(self, event): 
        print("Stopping timers and clearing memory...") 
        if self.timer.isActive(): 
            self.timer.stop() 
            event.accept() 

if __name__ == "__main__":
    gc.collect()
    app = QApplication(sys.argv)
    window = Lab15Window()
    window.show()
    sys.exit(app.exec())