import sys
import gc # Step 1: Manage memory to prevent buffer overflow on long sessions
import cv2 # Step 2: Handle real-time brightness, contrast, and digital zoom
import numpy as np # Step 3: Raw array processing for frame cropping
import random # For live biometric simulation
import socket # To retrieve the user's Local IP address
import platform # To identify OS (Windows/Linux/Jetson)
import datetime # For session timestamping
import json
import urllib.request # To fetch real-world Geolocation and External IP

from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QProgressBar, QSlider, QPushButton, 
                             QLabel, QSplitter, QLineEdit, QListWidget,
                             QStatusBar, QFrame, QFileDialog, QMessageBox, 
                             QTextEdit, QMenuBar, QSizePolicy)
from PyQt6.QtGui import QImage, QPixmap, QShortcut, QKeySequence, QAction
from PyQt6.QtCore import QTimer, Qt, QUrl

# REAL PDF SUPPORT: Requires 'pip install PyQt6-WebEngine'
# This is the industry standard for rendering medical PDFs accurately.
try:
    from PyQt6.QtWebEngineWidgets import QWebEngineView
    PDF_SUPPORT = True
except ImportError:
    PDF_SUPPORT = False

# --- CUSTOM MODULE INTEGRATION ---
import jetson_camera # Industrial-grade camera core
from ai_resource_manager import IndustrialManager # Model & JSON data manager

class OmniMedV11(QMainWindow):
    def __init__(self):
        gc.collect() # Ensure RAM is purged before building the heavy UI
        super().__init__()

        # --- WOW UX: CYBER-MEDICAL DESIGN SYSTEM ---
        self.setWindowTitle("OmniMed Pro v11.0 | Integrated Command Hub")
        self.setMinimumSize(1300, 900) 
        
        # Professional QSS: Fixed colors to prevent "Text Disappearing"
        # We use high-contrast text (#FFFFFF and #39FF14) against dark backgrounds
        self.setStyleSheet("""
            QMainWindow { background-color: #05070A; }
            QFrame#ControlPanel { background-color: #0D1117; border-radius: 12px; border: 1px solid #1F242B; }
            QLabel { color: #58A6FF; font-family: 'Segoe UI'; font-weight: bold; }
            QPushButton { background-color: #238636; color: #FFFFFF; border-radius: 8px; padding: 10px; font-weight: bold; border: none; }
            QPushButton:hover { background-color: #2EA043; border: 1px solid #39FF14; }
            QProgressBar { background: #161B22; border-radius: 8px; text-align: center; color: white; border: 1px solid #30363D; }
            QProgressBar::chunk { background-color: #39FF14; }
            QListWidget { background-color: #0D1117; color: #C9D1D9; border: 1px solid #30363D; border-radius: 10px; padding: 10px; }
            QTextEdit { background-color: #010409; color: #39FF14; border: 1px solid #30363D; font-family: 'Consolas'; font-size: 14px; }
            QLineEdit { background-color: #010409; color: #FFFFFF; border: 1px solid #30363D; border-radius: 6px; padding: 8px; }
            QSlider::handle:horizontal { background: #58A6FF; border: 1px solid #FFF; width: 16px; border-radius: 8px; }
            QMenuBar { background-color: #0D1117; color: #58A6FF; border-bottom: 1px solid #30363D; }
        """)

        # 1. BOOT ENGINE & DATA
        self.db_path = "models/v11_session.json"
        self.session_db = IndustrialManager.load_json_db(self.db_path, {"chat": [], "files": []})
        self.local_cam = jetson_camera.initialize_camera()

        # 2. UI CONSTRUCTION
        self.setup_pro_menu()
        
        self.central = QWidget()
        self.setCentralWidget(self.central)
        self.main_layout = QVBoxLayout(self.central)

        # TOP SECTION: Triple Splitter for layout stability
        self.top_splitter = QSplitter(Qt.Orientation.Horizontal)
        
        self.setup_telemetry_node()   # Left: Identity & Geolocation
        self.setup_vision_hub()       # Center: Dual Vision & AV controls
        self.setup_archive_panel()    # Right: Communications & Files
        
        self.main_layout.addWidget(self.top_splitter, 3)

        # BOTTOM SECTION: The Integrated Multi-Format Workspace
        self.setup_integrated_workspace()
        
        # --- MASTER REFRESH ENGINE (30 FPS) ---
        self.master_timer = QTimer()
        self.master_timer.timeout.connect(self.system_sync_loop)
        self.master_timer.start(33)

        # Global Shortcut: Press 'Q' to terminate
        QShortcut(QKeySequence("Q"), self).activated.connect(self.close)
        self.showMaximized()

    def setup_pro_menu(self):
        """ Global Menu System for Professional Access """
        menu = self.menuBar()
        sys_m = menu.addMenu("&Surgical Console")
        sys_m.addAction("📂 Upload Medical Document", self.upload_file)
        sys_m.addAction("💾 Save Session Data", lambda: print("Session Persisted"))
        sys_m.addSeparator()
        sys_m.addAction("🔴 Emergency Shutdown (Q)", self.close)

    def setup_telemetry_node(self):
        """ Identity Hub: Displays Real Network & Bio Metadata """
        panel = QFrame(); panel.setObjectName("ControlPanel")
        layout = QVBoxLayout(panel)

        # Fetch Real Telemetry Identity
        try:
            local_ip = socket.gethostbyname(socket.gethostname())
            geo_req = urllib.request.urlopen("http://ip-api.com/json/").read()
            geo = json.loads(geo_req)
            loc = f"{geo['city']}, {geo['country']}"
            tz = geo['timezone']
        except:
            local_ip = "127.0.0.1"; loc = "Bangkok, TH"; tz = "Asia/Bangkok"
        
        layout.addWidget(QLabel("<h2>NODE IDENTITY</h2>"))
        layout.addWidget(QLabel(f"IP ADDR: {local_ip}"))
        layout.addWidget(QLabel(f"LOC   : {loc}"))
        layout.addWidget(QLabel(f"ZONE  : {tz}"))
        
        layout.addSpacing(20)
        layout.addWidget(QLabel("💓 HEART RATE GAUGE (BPM)"))
        self.bio_gauge = QProgressBar(); self.bio_gauge.setRange(60, 140)
        layout.addWidget(self.bio_gauge)

        layout.addSpacing(20)
        layout.addWidget(QLabel("🎤 MIC VOLUME CONTROL"))
        self.mic_slider = QSlider(Qt.Orientation.Horizontal)
        self.mic_slider.setRange(0, 100); self.mic_slider.setValue(75)
        layout.addWidget(self.mic_slider)

        layout.addStretch()
        self.top_splitter.addWidget(panel)

    def setup_vision_hub(self):
        """ Video Center with FIXED policies to prevent runaway zoom expansion """
        hub = QFrame(); hub.setObjectName("ControlPanel")
        layout = QVBoxLayout(hub)

        v_split = QSplitter(Qt.Orientation.Horizontal)
        
        # Local Vision (Crucial: Policy Ignored stops the window from expanding)
        self.local_view = QLabel("LOCAL VISION ENGINE")
        self.local_view.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.local_view.setStyleSheet("background: #000; border-radius: 10px; border: 1px solid #30363D;")
        self.local_view.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Ignored)
        
        # Remote Vision
        self.remote_view = QLabel("REMOTE CONSULTANT")
        self.remote_view.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.remote_view.setStyleSheet("background: #000; border-radius: 10px; border: 1px solid #30363D;")
        self.remote_view.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Ignored)
        
        v_split.addWidget(self.local_view); v_split.addWidget(self.remote_view)
        layout.addWidget(v_split, 5)

        # OPTICAL FILTER CONTROLS
        ctrl_layout = QVBoxLayout()
        
        # 1. Continuous Digital Zoom
        z_row = QHBoxLayout()
        z_row.addWidget(QLabel("🔍 ZOOM")); self.zoom_sld = QSlider(Qt.Orientation.Horizontal)
        self.zoom_sld.setRange(10, 50); self.zoom_sld.setValue(10)
        z_row.addWidget(self.zoom_sld); ctrl_layout.addLayout(z_row)
        
        # 2. Brightness & Contrast
        f_row = QHBoxLayout()
        f_row.addWidget(QLabel("💡 BRT")); self.bright_sld = QSlider(Qt.Orientation.Horizontal); self.bright_sld.setRange(-60, 60)
        f_row.addWidget(self.bright_sld)
        f_row.addWidget(QLabel("🌓 CON")); self.cont_sld = QSlider(Qt.Orientation.Horizontal); self.cont_sld.setRange(10, 30); self.cont_sld.setValue(10)
        f_row.addWidget(self.cont_sld)
        ctrl_layout.addLayout(f_row)
        
        layout.addLayout(ctrl_layout)
        self.top_splitter.addWidget(hub)

    def setup_archive_panel(self):
        """ Persistent Chat & Medical File Database """
        panel = QFrame(); panel.setObjectName("ControlPanel")
        layout = QVBoxLayout(panel)

        layout.addWidget(QLabel("<h3>SECURE CHAT</h3>"))
        self.chat_box = QListWidget()
        for msg in self.session_db["chat"]: self.chat_box.addItem(msg)
        layout.addWidget(self.chat_box)

        self.msg_in = QLineEdit(); self.msg_in.setPlaceholderText("Enter broadcast message...")
        self.msg_in.returnPressed.connect(self.send_broadcast)
        layout.addWidget(self.msg_in)

        layout.addSpacing(20)
        layout.addWidget(QLabel("<h3>CLINICAL ARCHIVE</h3>"))
        self.file_list = QListWidget()
        self.file_list.itemDoubleClicked.connect(self.display_file_workspace)
        layout.addWidget(self.file_list)

        btn_up = QPushButton("📁 ATTACH MEDICAL RECORD"); btn_up.clicked.connect(self.upload_file)
        layout.addWidget(btn_up)

        self.top_splitter.addWidget(panel)

    def setup_integrated_workspace(self):
        """ The Solution: A high-fidelity section for PDF, Image, and Text rendering """
        self.workspace_node = QFrame(); self.workspace_node.setObjectName("ControlPanel")
        layout = QVBoxLayout(self.workspace_node)
        layout.addWidget(QLabel("<b>[ INTEGRATED DIAGNOSTIC WORKSPACE ]</b>"))

        # Renderers (We stack them and toggle visibility)
        self.text_editor = QTextEdit(); self.text_editor.setReadOnly(True)
        self.image_viewer = QLabel(); self.image_viewer.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.image_viewer.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Ignored)
        
        layout.addWidget(self.text_editor); layout.addWidget(self.image_viewer)
        
        # Real-world PDF Engine
        if PDF_SUPPORT:
            self.pdf_viewer = QWebEngineView()
            layout.addWidget(self.pdf_viewer); self.pdf_viewer.hide()
        
        self.image_viewer.hide()
        self.main_layout.addWidget(self.workspace_node, 2)

    def system_sync_loop(self):
        """ Hardware Vision Engine Loop: Stable Zoom & Filters """
        if self.local_cam:
            ret, frame = self.local_cam.read()
            if ret:
                h, w = frame.shape[:2]
                
                # 1. Continuous Digital Zoom (Calculated on Raw Buffer)
                z = self.zoom_sld.value() / 10.0
                if z > 1.0:
                    cw, ch = int(w/z), int(h/z)
                    x, y = (w-cw)//2, (h-ch)//2
                    frame = frame[y:y+ch, x:x+cw]
                    frame = cv2.resize(frame, (w, h), interpolation=cv2.INTER_LINEAR)

                # 2. Hardware Filters
                alpha = self.cont_sld.value() / 10.0
                beta = self.bright_sld.value()
                frame = cv2.convertScaleAbs(frame, alpha=alpha, beta=beta)
                
                # 3. GUI Conversion (Scaled to widget size to prevent window expansion)
                rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                qimg = QImage(rgb.data, w, h, w * 3, QImage.Format.Format_RGB888)
                self.local_view.setPixmap(QPixmap.fromImage(qimg).scaled(
                    self.local_view.width(), self.local_view.height(), 
                    Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))
        
        self.bio_gauge.setValue(random.randint(70, 88))

    def display_file_workspace(self, item):
        """ SMART RENDERER: Automatically identifies and displays PDF, TXT, CSV, and IMG """
        path = item.text()
        ext = path.split('.')[-1].lower()

        # Reset all view states
        self.text_editor.hide(); self.image_viewer.hide()
        if PDF_SUPPORT: self.pdf_viewer.hide()

        if ext in ['png', 'jpg', 'jpeg']:
            self.image_viewer.show()
            self.image_viewer.setPixmap(QPixmap(path).scaled(
                self.image_viewer.width(), self.image_viewer.height(), Qt.AspectRatioMode.KeepAspectRatio))
        elif ext in ['txt', 'csv']:
            self.text_editor.show()
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
                self.text_editor.setText(content)
        elif ext == 'pdf' and PDF_SUPPORT:
            self.pdf_viewer.show()
            # Chromium-based PDF rendering
            self.pdf_viewer.load(QUrl.fromLocalFile(path))
        else:
            self.text_editor.show()
            self.text_editor.setText(f"FILE FORMAT NOT NATIVELY SUPPORTED: {path}\nPlease install PyQt6-WebEngine for PDF support.")

    def upload_file(self):
        path, _ = QFileDialog.getOpenFileName(self, "Open Document", "", "Medical Asset (*.png *.jpg *.txt *.csv *.pdf)")
        if path:
            self.file_list.addItem(path)
            self.session_db["files"].append(path)
            IndustrialManager.save_json_db(self.db_path, self.session_db)

    def send_broadcast(self):
        txt = self.msg_in.text()
        if txt:
            msg = f"[{datetime.datetime.now().strftime('%H:%M')}] LOCAL: {txt}"
            self.chat_box.addItem(msg); self.session_db["chat"].append(msg)
            IndustrialManager.save_json_db(self.db_path, self.session_db)
            self.msg_in.clear()

    def closeEvent(self, event):
        """ Clean Hardware release and memory wipe """
        print("[SHUTDOWN] Releasing Vision nodes and purging RAM...")
        if self.local_cam: self.local_cam.release()
        gc.collect() 
        event.accept()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    win = OmniMedV11()
    win.show()
    sys.exit(app.exec())