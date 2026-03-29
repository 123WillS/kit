import sys
import gc
from PyQt6.QtWidgets import QApplication, QMainWindow, QPushButton
class CommercialApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Lab 1: Commercial Shell")
        self.resize(400, 300)
        self.btn_exit = QPushButton("Terminate Process", self)
        self.btn_exit.setGeometry(125, 130, 150, 40)
        self.btn_exit.clicked.connect(self.close)
    def closeEvent(self, event):
        print("Closing application...")
        event.accept()
if __name__ == "__main__":
    gc.collect()
    app = QApplication(sys.argv)
    window = CommercialApp()
    window.show()
    sys.exit(app.exec())
