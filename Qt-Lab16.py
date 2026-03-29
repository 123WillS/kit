import sys 
import gc 

from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
QLineEdit, QLabel, QPushButton) 
from PyQt6.QtCore import pyqtSignal, Qt 
from PyQt6.QtGui import QShortcut, QKeySequence 

class UserInputModule(QWidget): 
    name_changed = pyqtSignal(str) # Custom signal 

    def __init__(self): 
        super().__init__() 
        layout = QVBoxLayout(self) 
        self.input_field = QLineEdit() 
        self.input_field.setPlaceholderText("Enter new system name...") 
        self.btn_update = QPushButton("Sync Data") 
        self.btn_update.clicked.connect(self.send_data) 
        layout.addWidget(self.input_field) 
        layout.addWidget(self.btn_update) 
    def send_data(self): 
        self.name_changed.emit(self.input_field.text()) 
class Lab16Window(QMainWindow): 
    def __init__(self): 
        gc.collect() 
        super().__init__() 
        self.setWindowTitle("Lab 16: Signal-Based Communication") 
        self.resize(400, 300) 
        self.main_widget = QWidget() 
        self.setCentralWidget(self.main_widget) 
        self.layout = QVBoxLayout(self.main_widget) 
        self.display_label = QLabel("Current User: Administrator") 
        self.display_label.setAlignment(Qt.AlignmentFlag.AlignCenter) 
        self.layout.addWidget(self.display_label) 
        self.sub_module = UserInputModule() 
        self.layout.addWidget(self.sub_module) 
        # The key line: listen to the submodule's signal 
        self.sub_module.name_changed.connect(self.update_ui) 
        QShortcut(QKeySequence("Q"), self).activated.connect(self.close) 
        self.statusBar().showMessage("Press 'Q' to terminate program") 
    def update_ui(self, name): 
        self.display_label.setText(f"Current User: {name}")
        
if __name__ == "__main__":
    gc.collect()
    app = QApplication(sys.argv)
    window = Lab16Window()
    window.show()
    sys.exit(app.exec())
