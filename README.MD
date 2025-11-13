# 🌐 Website Status Checker (Python)

สคริปต์ Python สำหรับอ่านรายชื่อเว็บไซต์จากไฟล์ `urls.txt` แล้ววนตรวจสอบสถานะ (Status Code) ของแต่ละเว็บ เพื่อดูว่าเว็บไหนทำงานปกติ, ล่ม (Server Error), หรือไม่พบ (Not Found)

## ✨ คุณสมบัติ (Features)

* **อ่านจากไฟล์:** โหลดรายชื่อเว็บจากไฟล์ `urls.txt`
* **จัดการ URL อัตโนมัติ:** หากใส่ URL แค่ `google.com` (ไม่มี `http://` หรือ `https://`) สคริปต์จะเติม `https://` ให้เอง
* **ตรวจสอบอย่างรวดเร็ว:** ใช้ `requests.head()` (แทน `GET`) เพื่อขอเฉพาะ Headers ทำให้ตรวจสอบได้เร็วกว่าการโหลดทั้งหน้า
* **จัดการ Timeout:** ตั้งค่า Timeout (ค่าเริ่มต้น 5 วินาที) เพื่อไม่ให้สคริปต์ค้างหากเว็บใดเว็บหนึ่งไม่ตอบสนอง
* **รายงาน Error ชัดเจน:** แยกแยะระหว่าง `Connection Error` (เว็บไม่มีอยู่จริง), `Timeout`, และ `HTTP Error` (4xx/5xx)
* **สร้างไฟล์ตัวอย่าง:** หากรันสคริปต์โดยไม่มีไฟล์ `urls.txt` สคริปต์จะสร้างไฟล์ตัวอย่างให้ทันที

## 🛠️ การติดตั้ง

1.  Clone Repository นี้:
    ```bash
    git clone [URL_REPO_ของคุณ]
    cd [ชื่อโฟลเดอร์]
    ```
2.  ติดตั้ง Library ที่จำเป็น (ต้องการ `requests`):
    ```bash
    pip install requests
    ```

## 🚀 วิธีใช้งาน

1.  สร้างไฟล์ `urls.txt` ในโฟลเดอร์เดียวกับสคริปต์
2.  ใส่รายชื่อเว็บที่ต้องการตรวจสอบ (1 เว็บ ต่อ 1 บรรทัด)
    **ตัวอย่าง `urls.txt`:**
    ```
    [https://google.com](https://google.com)
    [https://github.com](https://github.com)
    odoo.com
    # สามารถใส่ # เพื่อ comment เว็บที่ไม่ต้องการเช็กชั่วคราว
    # [https://facebook.com](https://facebook.com)
    https://เว็บที่ไม่มีอยู่จริง.com
    ```
3.  รันสคริปต์ผ่าน Terminal:
    ```bash
    python check_sites.py
    ```

### ตัวอย่างผลลัพธ์ (Example Output)