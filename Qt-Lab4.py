import sys
import gc
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, 
QVBoxLayout, QCheckBox, QPushButton, QLabel)

class Lab4Window(QMainWindow):
    
    def __init__(self): 
        super().__init__() 
        self.setWindowTitle("Lab 4: Permissions Manager") 
        container = QWidget() 
        self.setCentralWidget(container) 
        layout = QVBoxLayout(container) 
        layout.addWidget(QLabel("Select System Permissions:")) 
        self.chk_read = QCheckBox("Read Files") 
        self.chk_write = QCheckBox("Write Files") 
        self.chk_delete = QCheckBox("Delete Files") 
        layout.addWidget(self.chk_read) 
        layout.addWidget(self.chk_write) 
        layout.addWidget(self.chk_delete) 
        self.btn_apply = QPushButton("Apply Settings") 
        self.btn_apply.clicked.connect(self.calculate_permissions) 
        layout.addWidget(self.btn_apply) 
        self.lbl_summary = QLabel("Permissions: None") 
        layout.addWidget(self.lbl_summary)
        
    def calculate_permissions(self): 
        perms = [] 
        if self.chk_read.isChecked(): perms.append("Read") 
        if self.chk_write.isChecked(): perms.append("Write") 
        if self.chk_delete.isChecked(): perms.append("Delete") 
        result = ", ".join(perms) if perms else "None" 
        self.lbl_summary.setText(f"Permissions: {result}")
        
if __name__ == "__main__":
    gc.collect()
    app = QApplication(sys.argv)
    window = Lab4Window()
    window.show()
    sys.exit(app.exec())
