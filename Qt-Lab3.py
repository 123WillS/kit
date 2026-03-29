import sys
import gc
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QRadioButton, QGroupBox, QLabel) 
class Lab3Window(QMainWindow): 
    def __init__(self):
        super().__init__() 
        self.setWindowTitle("Lab 3: Access Control") 
        container = QWidget() 
        self.setCentralWidget(container) 
        layout = QVBoxLayout(container) 
        self.group_box = QGroupBox("Select User Role") 
        group_layout = QVBoxLayout() 
        self.radio_admin = QRadioButton("Administrator") 
        self.radio_user = QRadioButton("Standard User") 
        self.radio_guest = QRadioButton("Guest") 
        self.radio_user.setChecked(True) 
        group_layout.addWidget(self.radio_admin) 
        group_layout.addWidget(self.radio_user) 
        group_layout.addWidget(self.radio_guest) 
        self.group_box.setLayout(group_layout) 
        layout.addWidget(self.group_box) 
        self.lbl_status = QLabel("Current Role: Standard User") 
        layout.addWidget(self.lbl_status)
        self.radio_admin.toggled.connect(self.role_changed) 
        self.radio_user.toggled.connect(self.role_changed) 
        self.radio_guest.toggled.connect(self.role_changed) 
    def role_changed(self): 
        button = self.sender() 
        if button.isChecked(): 
            self.lbl_status.setText(f"Current Role: {button.text()}")
        
if __name__ == "__main__":
    gc.collect()
    app = QApplication(sys.argv)
    window = Lab3Window()
    window.show()
    sys.exit(app.exec())

