import sys
import gc

from PyQt6.QtWidgets import QApplication, QMainWindow, QToolBar, QStatusBar
from PyQt6.QtGui import QAction 

class Lab8Window(QMainWindow): 
    
    def __init__(self): 
        super().__init__() 
        self.setWindowTitle("Lab 8: Menu & Toolbar System") 
        self.resize(500, 400) 
        self.exit_action = QAction("Exit App", self) 
        self.exit_action.triggered.connect(self.close) 
        self.exit_action.setShortcut("Ctrl+Q") 
        self.menu_bar = self.menuBar() 
        file_menu = self.menu_bar.addMenu("&File") 
        file_menu.addAction(self.exit_action) 
        self.toolbar = QToolBar("Main Toolbar") 
        self.addToolBar(self.toolbar) 
        self.toolbar.addAction(self.exit_action) 
        self.setStatusBar(QStatusBar(self)) 
        self.statusBar().showMessage("System Ready", 5000) 

if __name__ == "__main__":
    gc.collect()
    app = QApplication(sys.argv)
    window = Lab8Window()
    window.show()
    sys.exit(app.exec())