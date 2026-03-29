# ==========================================
# Module: Core Vision Engine (jetson_camera.py)
# Purpose: Industrial-grade camera core with Multi-Tier Fallback Architecture.
# Features: Persistent Telemetry, Aggressive GStreamer Probing, Zero-Latency Buffer
# ==========================================

import cv2
import time
import platform
import os
import sys
import threading
from typing import Any
import numpy as np
from datetime import datetime

# =========================================================
# 🎨 [LOGGER] Persistent Telemetry Dashboard
# =========================================================
class TerminalColors:
    START = '\033[95m'
    INPUT = '\033[96m'
    PROCESS = '\033[93m'
    OUTPUT = '\033[92m'
    ERROR = '\033[91m'
    ENDC = '\033[0m'

class VisualBootLogger:
    """Persistent Telemetry Dashboard for Terminal & GUI"""
    def __init__(self, window_name="Vision Engine Telemetry"):
        self.window_name = window_name
        self.width, self.height = 1000, 500
        self.bg = np.zeros((self.height, self.width, 3), dtype=np.uint8)
        self.logs: list = []
        
        for x in range(0, self.width, 40): 
            cv2.line(self.bg, (x, 0), (x, self.height), (20, 30, 20), 1)
        for y in range(0, self.height, 40): 
            cv2.line(self.bg, (0, y), (self.width, y), (20, 30, 20), 1)
            
        cv2.putText(self.bg, f"/// {self.window_name.upper()}", (20, 30), 
                    cv2.FONT_HERSHEY_DUPLEX, 0.7, (0, 255, 255), 1)
        cv2.line(self.bg, (20, 45), (self.width-20, 45), (0, 255, 255), 1)

    def log(self, phase: str, message: str):
        phase_colors = {"START": TerminalColors.START, "INPUT": TerminalColors.INPUT, "PROCESS": TerminalColors.PROCESS, "OUTPUT": TerminalColors.OUTPUT, "ERROR": TerminalColors.ERROR}
        gui_colors = {"START": (255, 0, 255), "INPUT": (255, 255, 0), "PROCESS": (0, 200, 255), "OUTPUT": (0, 255, 0), "ERROR": (0, 0, 255)}
        
        t_color = phase_colors.get(phase, TerminalColors.ENDC)
        g_color = gui_colors.get(phase, (255, 255, 255))
        
        print(f"{t_color}[{phase}]{TerminalColors.ENDC} {message}")
        
        timestamp = datetime.now().strftime('%H:%M:%S.%f')[:-3]
        gui_text = f"[{timestamp}] [{phase}] {message}"
        self.logs.append((gui_text, g_color))
        
        if len(self.logs) > 15: self.logs.pop(0) 
        self._render()

    def _render(self):
        display = self.bg.copy()
        for i, (txt, col) in enumerate(self.logs):
            cv2.putText(display, txt, (20, 75 + (i * 25)), cv2.FONT_HERSHEY_PLAIN, 1.1, col, 1, cv2.LINE_AA)
        cv2.imshow(self.window_name, display)
        cv2.waitKey(50) 

    def finish(self):
        self.log("OUTPUT", "[SYSTEM READY] Boot complete. Handing control to Main Application.")
        self.log("OUTPUT", "Telemetry dashboard will remain active alongside main program.")

# =========================================================
# 🧬 [NVIDIA HOLOSCAN SDK] Dynamic Integration
# =========================================================
try:
    from holoscan.core import Application, Operator
    from holoscan.operators import V4L2VideoCaptureOp
    HOLOSCAN_AVAILABLE = True
except ImportError:
    HOLOSCAN_AVAILABLE = False

if HOLOSCAN_AVAILABLE:
    class HoloscanFrameSink(Operator):
        def __init__(self, fragment, buffer_callback, *args, **kwargs):
            self.buffer_callback = buffer_callback
            super().__init__(fragment, *args, **kwargs)

        def setup(self, spec):
            spec.input("video_in")

        def compute(self, op_input, op_output, context): # pylint: disable=unused-argument
            msg = op_input.receive("video_in")
            if msg:
                try:
                    frame = np.asarray(msg)
                    frame_bgr = cv2.cvtColor(frame, cv2.COLOR_RGBA2BGR)
                    self.buffer_callback(frame_bgr)
                except Exception: pass # pylint: disable=broad-except

    class HoloscanVideoApp(Application):
        def __init__(self, device, width, height, callback):
            super().__init__()
            self.device, self.width, self.height, self.callback = device, width, height, callback

        def compose(self):
            source = V4L2VideoCaptureOp(self, name="v4l2_source", device=self.device, width=self.width, height=self.height)
            sink = HoloscanFrameSink(self, self.callback, name="numpy_sink")
            self.add_flow(source, sink, {("video_buffer_output", "video_in")})

    class HoloscanStream:
        def __init__(self, device, width, height):
            self.lock = threading.Lock()
            self.frame, self.ret, self.stopped = None, False, False
            self.tech_specs: dict = {}
            self.logger: Any = None 
            self.app = HoloscanVideoApp(device, width, height, self._buffer_callback)
            self.thread = threading.Thread(target=self._run_app, daemon=True)
            self.thread.start()

        def _buffer_callback(self, frame):
            with self.lock:
                self.frame, self.ret = frame, True

        def _run_app(self):
            try: self.app.run()
            except Exception: self.stopped = True # pylint: disable=broad-except

        def read(self):
            with self.lock: return self.ret, (self.frame.copy() if self.frame is not None else None)
        def isOpened(self): return not self.stopped
        def release(self): self.stopped = True
        def get_technical_telemetry(self): return self.tech_specs

# =========================================================
# ⚙️ [THREADING] Zero-Latency Buffer Wrapper
# =========================================================
class CameraStream:
    def __init__(self, cap, tech_specs):
        self.cap, self.tech_specs = cap, tech_specs
        self.lock = threading.Lock()
        self.ret, self.frame = self.cap.read()
        self.stopped = False
        self.logger: Any = None 
        self.thread = threading.Thread(target=self.update, daemon=True)
        self.thread.start()

    def update(self):
        while not self.stopped:
            if not self.cap.isOpened(): break
            ret, frame = self.cap.read()
            with self.lock:
                self.ret = ret
                if ret: self.frame = frame
            if not ret: break

    def read(self):
        with self.lock: return self.ret, (self.frame.copy() if self.frame is not None else None)
    def isOpened(self): return self.cap.isOpened() and not self.stopped
    def release(self):
        self.stopped = True
        self.cap.release()
    def get_technical_telemetry(self): return self.tech_specs

# =========================================================
# 🌍 [UTILITIES] Environment & Maximum-Effort Pipelines
# =========================================================
def detect_environment():
    sys_os = platform.system()
    is_jetson = False
    if sys_os == "Linux":
        try:
            with open('/sys/firmware/devicetree/base/model', 'r', encoding='utf-8') as file:
                if 'NVIDIA' in file.read(): is_jetson = True
        except FileNotFoundError: pass
    return sys_os, is_jetson

def get_pipelines(device, width, height):
    # Ensure cam_id is just the number (e.g., "0") for nvarguscamerasrc
    cam_id = str(device).replace('/dev/video', '') 
    
    # Ensure dev_path is the full Linux path (e.g., "/dev/video0") for v4l2src
    dev_path = device if isinstance(device, str) and '/dev/video' in device else f"/dev/video{cam_id}"
    
    return [
        {
            "name": "CSI/MIPI Ribbon (NVMM)", "backend": "GSTREAMER (nvarguscamerasrc)", 
            "decoder_engine": "Hardware ISP + nvvidconv", "memory_alloc": "NVMM -> CPU", "fourcc_hex": "NV12",
            "pipe_str": f"nvarguscamerasrc sensor-id={cam_id} ! video/x-raw(memory:NVMM), width={width}, height={height}, format=NV12, framerate=30/1 ! nvvidconv ! video/x-raw, format=BGRx ! videoconvert ! video/x-raw, format=BGR ! appsink drop=1 sync=false"
        },
        {
            "name": "USB IP/Industrial (H.264)", "backend": "GSTREAMER (v4l2src)", 
            "decoder_engine": "nvv4l2decoder", "memory_alloc": "NVMM -> CPU", "fourcc_hex": "H264",
            "pipe_str": f"v4l2src device={dev_path} ! video/x-h264, width={width}, height={height} ! h264parse ! nvv4l2decoder ! nvvidconv ! video/x-raw, format=BGRx ! videoconvert ! video/x-raw, format=BGR ! appsink drop=1 sync=false"
        },
        {
            "name": "USB Standard Webcam (MJPEG)", "backend": "GSTREAMER (v4l2src)", 
            "decoder_engine": "nvv4l2decoder mjpeg=1", "memory_alloc": "NVMM -> CPU", "fourcc_hex": "MJPG",
            "pipe_str": f"v4l2src device={dev_path} ! image/jpeg, width={width}, height={height} ! nvv4l2decoder mjpeg=1 ! nvvidconv ! video/x-raw, format=BGRx ! videoconvert ! video/x-raw, format=BGR ! appsink drop=1 sync=false"
        },
        {
            "name": "USB Machine Vision (RAW/YUYV)", "backend": "GSTREAMER (v4l2src)", 
            "decoder_engine": "nvvidconv", "memory_alloc": "CPU -> NVMM -> CPU", "fourcc_hex": "YUYV",
            "pipe_str": f"v4l2src device={dev_path} ! video/x-raw, width={width}, height={height} ! nvvidconv ! video/x-raw, format=BGRx ! videoconvert ! video/x-raw, format=BGR ! appsink drop=1 sync=false"
        }
    ]

# =========================================================
# 🚀 [MAIN INIT] Core Factory Function with Logging
# =========================================================
def initialize_camera(device=None, width=1280, height=720):
    logger = VisualBootLogger()
    
    logger.log("START", "Initiating Core Vision Engine Setup...")
    logger.log("START", f"Host OS   : {platform.system()} {platform.release()} ({platform.machine()})")
    logger.log("START", f"Python Ver: {platform.python_version()} | Exec: {sys.executable.split(os.sep)[-1]}")
    logger.log("START", f"OpenCV Ver: {cv2.__version__}")
    logger.log("START", f"NumPy Ver : {np.__version__}")
    logger.log("START", f"Holoscan  : {'[INSTALLED & ACTIVE]' if HOLOSCAN_AVAILABLE else '[NOT DETECTED]'}")
    
    sys_os, is_jetson = detect_environment()
    
    if device is None:
        device = "/dev/video0" if sys_os == "Linux" else 0
        logger.log("INPUT", f"Auto-selected device target: {device}")
    else:
        logger.log("INPUT", f"Manual target provided: {device}")
        
    logger.log("INPUT", f"Requested Resolution Matrix: {width}x{height}")

    cap: Any = None
    
    # --- PROCESS: TIER 1 (Holoscan) ---
    logger.log("PROCESS", "Probing Tier 1: Holoscan SDK Infrastructure...")
    if is_jetson and HOLOSCAN_AVAILABLE:
        try:
            holo_cap = HoloscanStream(device, width, height)
            logger.log("PROCESS", "Holoscan instance created. Waiting for graph execution...")
            time.sleep(1.0) 
            ret, frame = holo_cap.read()
            if ret and frame is not None:
                cap = holo_cap
                cap.tech_specs = {"name": "Holoscan SDK", "backend": "HOLOSCAN", "decoder_engine": "GXF Graph", "memory_alloc": "DLPack Zero-Copy", "fourcc_hex": "RGBA->BGR", "gstreamer_active": True}
                logger.log("OUTPUT", "[SUCCESS] Tier 1 Holoscan Connection Locked.")
            else:
                holo_cap.release()
                logger.log("PROCESS", "[FAILED] Holoscan buffer empty. Falling back...")
        except Exception as e: # pylint: disable=broad-except
            logger.log("ERROR", f"Holoscan execution error: {str(e)}")
    else:
        logger.log("PROCESS", "Tier 1 Skipped (Requirements not met).")

    # --- PROCESS: TIER 2 (GStreamer - Aggressive Probing) ---
    if cap is None:
        logger.log("PROCESS", "Probing Tier 2: Aggressive GStreamer Hardware Acceleration...")
        if is_jetson:
            os.environ["OPENCV_LOG_LEVEL"] = "FATAL"
            for spec in get_pipelines(device, width, height):
                logger.log("PROCESS", f"Testing: {spec['name']}...")
                
                # Test the pipeline
                gst_cap = cv2.VideoCapture(spec['pipe_str'], cv2.CAP_GSTREAMER)
                if gst_cap.isOpened():
                    ret, frame = gst_cap.read()
                    if ret and frame is not None:
                        cap = CameraStream(gst_cap, spec)
                        cap.tech_specs['gstreamer_active'] = True
                        logger.log("OUTPUT", f"[SUCCESS] Tier 2 Pipeline '{spec['name']}' Locked.")
                        break
                    else:
                        gst_cap.release()
                        logger.log("PROCESS", " -> [REJECTED] Pipeline opened but buffer is dry.")
                else:
                    logger.log("PROCESS", " -> [REJECTED] Hardware incompatible with pipeline.")
        else:
            logger.log("PROCESS", "Tier 2 Skipped (GStreamer NVMM is Jetson-exclusive).")

    # --- PROCESS: TIER 3 (Native API Fallback) ---
    if cap is None:
        logger.log("PROCESS", "Probing Tier 3: Native OS System APIs...")
        backend = cv2.CAP_V4L2 if sys_os == "Linux" else cv2.CAP_ANY
        cam_id = device if isinstance(device, int) else (int(device.replace('/dev/video', '')) if sys_os != "Linux" and isinstance(device, str) and '/dev/video' in device else device)

        native_cap = cv2.VideoCapture(cam_id, backend)
        if native_cap.isOpened():
            native_cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
            native_cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
            
            spec = {"name": f"Native API ({native_cap.getBackendName()})", "backend": native_cap.getBackendName(), "decoder_engine": "Software CPU", "memory_alloc": "System RAM", "fourcc_hex": "RAW/Auto", "gstreamer_active": False}
            cap = CameraStream(native_cap, spec)
            logger.log("OUTPUT", "[SUCCESS] Tier 3 Native Interface Locked.")
        else:
            logger.log("ERROR", "All Tiers exhausted. Unable to secure video feed.")

    if cap is not None:
        cap.logger = logger
        logger.finish() 
        return cap
    
    logger.log("ERROR", "Vision Engine failed to boot. Aborting.")
    cv2.waitKey(3000)
    return None

# =========================================================
# 📊 [DIAGNOSTICS] HUD & Testing Interface
# =========================================================
def draw_telemetry(frame, specs, current_fps):
    h, _ = frame.shape[:2]
    cv2.rectangle(frame, (10, h-120), (450, h-10), (20, 20, 20), -1)
    cv2.rectangle(frame, (10, h-120), (450, h-10), (0, 255, 255), 1)
    color = (0, 255, 0) if specs.get('gstreamer_active') else (0, 165, 255)
    
    info = [
        f"ENGINE : {specs.get('name', 'UNKNOWN')}", 
        f"BACKEND: {specs.get('backend', 'UNKNOWN')}", 
        f"ALLOC  : {specs.get('memory_alloc', 'UNKNOWN')}", 
        f"FPS    : {current_fps:.1f} (Zero-Latency Thread)"
    ]
    for i, txt in enumerate(info):
        cv2.putText(frame, txt, (20, h-90+(i*25)), cv2.FONT_HERSHEY_PLAIN, 1.2, color, 1, cv2.LINE_AA)
    return frame

def main():
    print("[*] Running module directly for Diagnostic Test...")
    c = initialize_camera()
    
    if c is not None:
        p_time = time.time()
        fps_val = 0.0
        c.logger.log("PROCESS", "Main diagnostic loop initialized.")
        
        while True:
            r, frame_data = c.read()
            if not r: break
                
            current_time = time.time()
            time_diff = current_time - p_time
            if time_diff > 0: fps_val = 1.0 / time_diff
            p_time = current_time
            
            hud_frame = draw_telemetry(frame_data, c.get_technical_telemetry(), fps_val)
            cv2.imshow("Main Application View", hud_frame)
            if cv2.waitKey(1) & 0xFF == ord('q'): break
                
        c.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    main()