import sys 
import gc

from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
QHBoxLayout, QSplitter, QScrollArea, QLabel, 
QPushButton, QFrame, QStatusBar, QMessageBox) 
from PyQt6.QtCore import Qt 
from PyQt6.QtGui import QShortcut, QKeySequence

class Lab19Window(QMainWindow):
        
    def __init__(self): 
        gc.collect() 
        super().__init__() 
        self.setWindowTitle("Lab 19: Interactive AI Resource Dashboard") 
        self.resize(1100, 700) 
        self.master_splitter = QSplitter(Qt.Orientation.Horizontal) 
        self.setCentralWidget(self.master_splitter) 
        # --- Sidebar --- 
        self.sidebar = QFrame() 
        self.sidebar.setStyleSheet( 
        "background-color: #1a1a1b; min-width: 180px;" 
        ) 
        side_layout = QVBoxLayout(self.sidebar) 
        lbl_nav = QLabel("SYSTEM MENU") 
        lbl_nav.setStyleSheet( 
        "color: #00d4ff; font-weight: bold; margin-bottom: 10px;" 
        ) 
        side_layout.addWidget(lbl_nav) 
        for name in ["Camera Config", "Model Manager", 
            "Log Viewer", "Network"]: 
            btn = QPushButton(name) 
            btn.setStyleSheet( 
            "text-align: left; padding: 12px; " 
            "color: white; background: #2d2d2e; border: none;" 
            ) 
            btn.clicked.connect( 
        lambda checked, n=name: self.on_menu_click(n) 
        ) 
        side_layout.addWidget(btn) 
        side_layout.addStretch() 
        self.master_splitter.addWidget(self.sidebar) 
        # --- Scrollable Workspace --- 
        self.scroll_area = QScrollArea() 
        self.scroll_area.setWidgetResizable(True) 
        self.canvas = QWidget() 
        self.canvas.setStyleSheet("background-color: #f4f4f4;") 
        self.canvas_layout = QVBoxLayout(self.canvas) 
        for i in range(1, 21): 
            row = QFrame() 
            row.setFrameShape(QFrame.Shape.StyledPanel) 
            row.setStyleSheet( 
            "background-color: white; border-radius: 5px; margin: 2px;" 
            ) 
            row_layout = QHBoxLayout(row) 
            row_layout.addWidget(QLabel(f"<b>Resource ID:</b> AI-SCAN-00{i}")) 
            row_layout.addWidget(QLabel("<i>Status:</i> Active")) 
            btn_view = QPushButton("View Metrics") 
            btn_view.setFixedWidth(120) 
            btn_view.clicked.connect( 
        lambda checked, id=i: self.on_view_details(id) 
        ) 
        row_layout.addWidget(btn_view) 
        self.canvas_layout.addWidget(row) 
        self.scroll_area.setWidget(self.canvas) 
        self.master_splitter.addWidget(self.scroll_area) 
        self.master_splitter.setSizes([200, 800]) 
        self.status_bar = QStatusBar(self) 
        self.setStatusBar(self.status_bar) 
        self.status_bar.showMessage("Ready. Press 'Q' to Exit.") 
        QShortcut(QKeySequence("Q"), self).activated.connect(self.close)
        
    def on_menu_click(self, menu_name): 
        self.status_bar.showMessage(f"Switching to: {menu_name}", 3000)
        
    def on_view_details(self, resource_id): 
        self.status_bar.showMessage( 
        f"Loading data for Resource #00{resource_id}", 2000 
        ) 
        QMessageBox.information(self, "Resource Detail", 
        f"Accessing telemetry for AI-SCAN-00{resource_id}.")
        
if __name__ == "__main__":
    gc.collect()
    app = QApplication(sys.argv)
    window = Lab19Window()
    window.show()
    sys.exit(app.exec())
