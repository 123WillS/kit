import sys 
import gc 
import sqlite3 

from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
QListWidget, QLineEdit, QPushButton) 
from PyQt6.QtGui import QShortcut, QKeySequence 

class Lab18Window(QMainWindow): 
    def __init__(self): 
        gc.collect() 
        super().__init__() 
        self.setWindowTitle("Lab 18: Database Persistence") 
        self.db_conn = sqlite3.connect("system_data.db") 
        self.cursor = self.db_conn.cursor() 
        self.cursor.execute( 
        "CREATE TABLE IF NOT EXISTS logs (content TEXT)" 
        ) 
        self.db_conn.commit() 
        container = QWidget() 
        self.setCentralWidget(container) 
        layout = QVBoxLayout(container) 
        self.list_view = QListWidget() 
        self.input_field = QLineEdit() 
        self.input_field.setPlaceholderText("Enter data to save in DB...") 

        self.btn_save = QPushButton("Commit to Database") 
        layout.addWidget(self.list_view) 
        layout.addWidget(self.input_field) 
        layout.addWidget(self.btn_save)  
        self.btn_save.clicked.connect(self.save_to_db) 
        self.refresh_list() 
        QShortcut(QKeySequence("Q"), self).activated.connect(self.close) 
    def save_to_db(self): 
        text = self.input_field.text() 
        if text: 
            self.cursor.execute( 
            "INSERT INTO logs (content) VALUES (?)", (text,) 
            ) 
            self.db_conn.commit() 
            self.input_field.clear() 
            self.refresh_list() 
    def refresh_list(self): 
        self.list_view.clear() 
        self.cursor.execute("SELECT content FROM logs") 
        for row in self.cursor.fetchall(): 
            self.list_view.addItem(row[0]) 
    def closeEvent(self, event): 
        print("Closing Database connection safely...") 
        self.db_conn.close() 
        event.accept()
        
if __name__ == "__main__":
    gc.collect()
    app = QApplication(sys.argv)
    window = Lab18Window()
    window.show()
    sys.exit(app.exec())
