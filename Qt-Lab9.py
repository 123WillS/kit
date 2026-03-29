import sys
import gc

from PyQt6.QtWidgets import QApplication, QMainWindow, QPushButton, QMessageBox 

class Lab9Window(QMainWindow): 
    
    def __init__(self): 
        super().__init__() 
        self.setWindowTitle("Lab 9: Popup Dialogs") 
        self.btn_delete = QPushButton("Delete Data Database", self) 
        self.btn_delete.setGeometry(100, 100, 200, 50) 
        self.btn_delete.clicked.connect(self.confirm_action) 
   
    def confirm_action(self): 
        msg = QMessageBox() 
        msg.setIcon(QMessageBox.Icon.Warning) 
        msg.setWindowTitle("Danger!") 
        msg.setText("Are you sure you want to delete all data?") 
        msg.setStandardButtons( 
        QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No 
        ) 
        response = msg.exec() 
        if response == QMessageBox.StandardButton.Yes: 
            print("Action Confirmed.") 
        else: 
            print("Action Cancelled.") 

if __name__ == "__main__":
    gc.collect()
    app = QApplication(sys.argv)
    window = Lab9Window()
    window.show()
    sys.exit(app.exec())