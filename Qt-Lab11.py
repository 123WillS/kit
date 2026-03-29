import sys 
import gc

from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, 
QVBoxLayout, QPushButton, QTextEdit, QFileDialog) 

class Lab11Window(QMainWindow): 
   
    def __init__(self): 
        super().__init__() 
        gc.collect() 
        self.setWindowTitle("Lab 11: File Explorer Integration") 
        self.resize(600, 400) 
        self.container = QWidget() 
        self.setCentralWidget(self.container) 
        self.layout = QVBoxLayout(self.container) 
        self.text_editor = QTextEdit() 
        self.layout.addWidget(self.text_editor) 
        self.btn_open = QPushButton("Open Document (.txt)") 
        self.btn_open.clicked.connect(self.open_file_dialog) 
        self.layout.addWidget(self.btn_open) 
    def open_file_dialog(self): 
        file_path, _ = QFileDialog.getOpenFileName( 
        self, 
        "Select a Text File", 
        "", 
        "Text Files (*.txt);;All Files (*)" 
        ) 
        if file_path: 
            with open(file_path, 'r', encoding='utf-8') as file:  
                content = file.read() 
                self.text_editor.setText(content) 

    def closeEvent(self, event): 
        print("Closing Lab 11 and purging memory...") 
        self.text_editor.clear() 
        event.accept() 

if __name__ == "__main__":
    gc.collect()
    app = QApplication(sys.argv)
    window = Lab11Window()
    window.show()
    sys.exit(app.exec())
