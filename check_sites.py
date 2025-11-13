import requests
import os
import time

# ชื่อไฟล์ที่เก็บ URL
URL_FILE = 'urls.txt'

# ตั้งค่า Timeout (วินาที) ที่จะรอเว็บตอบกลับ
REQUEST_TIMEOUT = 5

# ตั้งค่า User-Agent เพื่อแกล้งทำตัวเป็นเบราว์เซอร์
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.36'
}

def check_website_status(url):
    """
    ฟังก์ชันสำหรับตรวจสอบสถานะของ URL เดียว
    """
    try:
        # --- 1. จัดการ URL ที่ไม่สมบูรณ์ ---
        # ถ้าผู้ใช้ใส่แค่ "google.com" ให้เราเติม "https://" ให้
        if not (url.startswith('http://') or url.startswith('https://')):
            url = 'https://' + url
            print(f"(เติม https://) -> {url}")
        
        # --- 2. ยิง Request ---
        # เราใช้ .head() แทน .get() เพราะเร็วกว่า
        # .head() จะขอแค่ "หัวข้อ" (headers) โดยไม่ดาวน์โหลดเนื้อหาเว็บทั้งหน้า
        response = requests.head(url, headers=HEADERS, timeout=REQUEST_TIMEOUT, allow_redirects=True)
        
        # --- 3. ประเมินผล (Success) ---
        status_code = response.status_code
        if 200 <= status_code <= 299:
            print(f"✅ OK ({status_code})")
        elif 300 <= status_code <= 399:
            print(f"⚠️ Redirect ({status_code})")
        elif 400 <= status_code <= 499:
            print(f"❌ Client Error ({status_code})")
        elif 500 <= status_code <= 599:
            print(f"🔥 Server Error ({status_code})")
        else:
            print(f"❓ Unknown Status ({status_code})")

    # --- 4. ประเมินผล (Failure) ---
    except requests.exceptions.ConnectionError:
        print(f"⛔ FAILED (Connection Error: ไม่พบเซิร์ฟเวอร์ หรือ DNS ผิดพลาด)")
    except requests.exceptions.Timeout:
        print(f"⛔ FAILED (Timeout: เว็บตอบกลับช้าเกิน {REQUEST_TIMEOUT} วินาที)")
    except requests.exceptions.RequestException as e:
        # ดักจับ Error อื่นๆ ทั้งหมดจาก requests
        print(f"⛔ FAILED (Error: {e})")
    except Exception as e:
        # ดักจับ Error ที่คาดไม่ถึง
        print(f"⛔ FAILED (An unexpected error occurred: {e})")


# --- ส่วนหลักของโปรแกรม (Main Program) ---
if __name__ == "__main__":
    print("--- 🌐 Website Status Checker ---")
    
    # 1. ตรวจสอบว่าไฟล์ urls.txt อยู่ที่นี่หรือไม่
    if not os.path.exists(URL_FILE):
        print(f"Error: ไม่พบไฟล์ {URL_FILE}")
        print(f"กรุณาสร้างไฟล์ {URL_FILE} และใส่รายชื่อเว็บที่ต้องการตรวจสอบ (1 เว็บต่อ 1 บรรทัด)")
        # สร้างไฟล์ตัวอย่างให้ผู้ใช้
        # เขียนไฟล์ตัวอย่างด้วย UTF-8
        with open(URL_FILE, 'w', encoding='utf-8') as f:
            f.write("https://google.com\n")
            f.write("https://github.com\n")
        print(f"ได้สร้างไฟล์ {URL_FILE} ตัวอย่างให้แล้ว")
        exit() # ออกจากโปรแกรม

    # 2. อ่านไฟล์ (รองรับ encoding หลายตัว)
    print(f"กำลังอ่านรายชื่อเว็บจาก {URL_FILE}...")
    def read_lines_with_encoding_fallback(path):
        # อ่านเป็น binary แล้วลอง decode ด้วย encodings ยอดนิยม
        encodings_to_try = ('utf-8-sig', 'utf-8', 'cp1252', 'latin-1')
        with open(path, 'rb') as bf:
            raw = bf.read()
        for enc in encodings_to_try:
            try:
                text = raw.decode(enc)
                # คืนเป็นรายการบรรทัด เหมือน readlines()
                return [line + "\n" for line in text.splitlines()]
            except UnicodeDecodeError:
                continue
        # ถ้าทุกอย่างล้มเหลว ให้ decode แบบ replace เพื่อไม่ให้โปรแกรม crash
        text = raw.decode('latin-1', errors='replace')
        return [line + "\n" for line in text.splitlines()]

    urls_to_check = read_lines_with_encoding_fallback(URL_FILE)

    if not urls_to_check:
        print("Error: ไฟล์ urls.txt ว่างเปล่า")
        exit()

    print("-" * 30)
    
    # 3. วนลูปตรวจสอบทีละเว็บ
    for line in urls_to_check:
        url = line.strip() # .strip() เพื่อลบช่องว่าง หรือ Enter ที่ติดมา
        
        # ข้ามบรรทัดที่ว่างเปล่า หรือ บรรทัดที่เป็น comment
        if not url or url.startswith('#'):
            continue
            
        print(f"Checking: {url}")
        check_website_status(url)
        print("-" * 30)
        time.sleep(0.5) # (ไม่บังคับ) หน่วงเวลาเล็กน้อยกันยิง API ถี่ไป

    print("✅ ตรวจสอบเสร็จสิ้น!")