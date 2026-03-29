# ==========================================
# File Name: ai_resource_manager.py
# Purpose: ระบบผู้จัดการทรัพยากร AI ดาวน์โหลดไฟล์โมเดลอัตโนมัติ (Auto-Downloader)
# ==========================================
import os
import urllib.request
import json

class IndustrialManager:
    @staticmethod
    def ensure_model(filename, primary_url, fallback_url):
        # สร้างโฟลเดอร์ชื่อ 'models' อัตโนมัติหากยังไม่มี
        os.makedirs("models", exist_ok=True)
        filepath = os.path.join("models", filename)
        
        # ตรวจสอบว่ามีไฟล์อยู่แล้วหรือไม่
        if not os.path.exists(filepath):
            print(f"[SYSTEM] ไม่พบไฟล์ {filename} ในเครื่อง. กำลังเริ่มต้นดาวน์โหลดอัตโนมัติ...")
            try:
                print(f"[SYSTEM] กำลังดาวน์โหลดจากช่องทางหลัก (Primary URL)...")
                urllib.request.urlretrieve(primary_url, filepath)
                print(f"[SYSTEM] โหลดสำเร็จ! เซฟไฟล์ไว้ที่: {filepath}")
            except Exception as e:
                print(f"[WARNING] ช่องทางหลักล้มเหลว ({e}). กำลังลองช่องทางสำรอง (Fallback)...")
                try:
                    urllib.request.urlretrieve(fallback_url, filepath)
                    print(f"[SYSTEM] โหลดสำเร็จผ่านช่องทางสำรอง!")
                except Exception as e2:
                    print(f"[FATAL ERROR] ไม่สามารถดาวน์โหลดได้ กรุณาต่ออินเทอร์เน็ต หรือดาวน์โหลดเองที่: {primary_url}")
                    raise SystemExit
        return filepath

    @staticmethod
    def load_json_db(filepath, default_data):
        if os.path.exists(filepath):
            with open(filepath, 'r', encoding='utf-8') as f: return json.load(f)
        return default_data

    @staticmethod
    def save_json_db(filepath, data):
        with open(filepath, 'w', encoding='utf-8') as f: json.dump(data, f, indent=4)