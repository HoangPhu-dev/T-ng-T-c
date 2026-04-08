import time
import random
import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

# ==========================================================
# 🚀 HỆ THỐNG TRỪNG PHẠT - AUTHOR: HOANGPHU
# ==========================================================
CONFIG = {
    "VERSION": "V1 - ULTRA LOOP (ANTI-LIVE)",
    "AUTHOR": "HoangPhu",
    "TARGET": "61585654592110",
    "COOKIE": "datr=uvumacn4sFfkib5srAc4Bvl-; sb=uvumadlheCmSG3kcWVZMw83S; c_user=61570220536465; xs=5%3AgEwAcXYyCWN64Q%3A2%3A1772551128%3A-1%3A-1; pas=61570220536465%3Aqo7tH9an03; locale=vi_VN; fbl_st=100632671%3BT%3A29592613; fr=0d0dyGuXt7jyoAvzc.AWcwZavDdAeR34QHmZQ4dFcxlsayqe5OXFm64xJYFA_TQqxjXt8.Bppvu6.AAA.0.0.Bp1h8P.AWd8HwPIgKyK7RzCy61cgEtHiyM;",
}

def banner():
    os.system('clear')
    print(" ⚡️ " + "—"*40 + " ⚡️ ")
    print(f" 🔥  PROJECT: {CONFIG['VERSION']}")
    print(f" 👤  AUTHOR : {CONFIG['AUTHOR']}")
    print(f" 🎯  TARGET : {CONFIG['TARGET']}")
    print(f" 🛡  METHOD : MACAU TUT REPETITION")
    print(" ⚡️ " + "—"*40 + " ⚡️ \n")

def pro_log(icon, msg):
    print(f" [{icon}] [{time.strftime('%H:%M:%S')}] ➜ {msg}")

def init_driver():
    opts = Options()
    opts.add_argument("--headless")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")
    opts.binary_location = "/usr/bin/google-chrome"
    opts.add_argument("user-agent=Mozilla/5.0 (Linux; Android 13; SM-S918B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Mobile Safari/537.36")
    return webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=opts)

# ==========================================================
# 🧨 CORE ATTACK - VÒNG LẶP TRỪNG PHẠT
# ==========================================================
def attack_loop():
    banner()
    driver = init_driver()
    wait = WebDriverWait(driver, 25)
    
    try:
        # --- ĐĂNG NHẬP ---
        pro_log("🔑", "Đang nạp Cookie xác thực siêu cấp...")
        driver.get("https://m.facebook.com")
        for c in CONFIG['COOKIE'].split(';'):
            if '=' in c:
                n, v = c.strip().split('=', 1)
                driver.add_cookie({"name": n, "value": v, "domain": ".facebook.com"})
        driver.refresh()
        time.sleep(5)
        
        if "login" in driver.current_url:
            pro_log("❌", "Cookie Die! Vui lòng cập nhật lại.")
            return

        pro_log("✅", "Via HoangPhu đã sẵn sàng chiến đấu!")

        # --- VÒNG LẶP TẤN CÔNG ĐẾN KHI KHÓA ---
        attempt = 1
        while attempt <= 5: # Chạy 5 đợt tấn công liên tiếp
            pro_log("🚀", f"BẮT ĐẦU ĐỢT TẤN CÔNG THỨ {attempt}...")
            driver.get(f"https://m.facebook.com/profile.php?id={CONFIG['TARGET']}")
            time.sleep(5)

            try:
                # 1. Mở Menu
                dots = wait.until(EC.element_to_be_clickable((By.XPATH, "//div[contains(@aria-label, 'khác')] | //div[@data-sigil='m-profile-action-menu']")))
                driver.execute_script("arguments[0].click();", dots)
                time.sleep(2)

                # 2. Click Report
                report = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[contains(text(), 'Báo cáo') or contains(text(), 'Report')]")))
                driver.execute_script("arguments[0].click();", report)
                time.sleep(3)

                # 3. Chọn lý do biến thiên (Thay đổi lý do để AI không chặn spam)
                reasons = ["Giả mạo", "Tài khoản giả mạo", "Tên giả"]
                reason_text = random.choice(reasons)
                pro_log("🔥", f"Đang vả gậy: {reason_text}")
                
                target_reason = wait.until(EC.element_to_be_clickable((By.XPATH, f"//*[contains(text(), '{reason_text}')]")))
                driver.execute_script("arguments[0].click();", target_reason)
                time.sleep(2)

                if "Giả mạo" in reason_text:
                    me = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[contains(text(), 'Tôi') or contains(text(), 'Me')]")))
                    driver.execute_script("arguments[0].click();", me)
                    time.sleep(2)

                # 4. Gửi lệnh
                for _ in range(3):
                    try:
                        btn = driver.find_element(By.XPATH, "//div[@role='button'][@aria-label='Gửi' or @aria-label='Tiếp' or @aria-label='Xong' or @aria-label='Submit']")
                        driver.execute_script("arguments[0].click();", btn)
                        time.sleep(2)
                    except: break
                
                pro_log("✨", f"Đợt {attempt} thành công. Nghỉ 10s tránh quét...")
                time.sleep(10)
                attempt += 1

            except Exception as inner_e:
                pro_log("⚠️", "Nút bấm bị ẩn hoặc acc đã bắt đầu dính FAQ. Đang thử lại...")
                driver.refresh()
                time.sleep(5)
                attempt += 1

        pro_log("🏆", "--- TỔNG LỰC HOÀN TẤT: ACC ĐÃ ĂN NO GẬY! ---")

    except Exception as e:
        pro_log("⛔", f"Lỗi hệ thống: {str(e)[:50]}")
    finally:
        driver.quit()
        pro_log("🔌", "Hệ thống nghỉ ngơi.")

if __name__ == "__main__":
    attack_loop()
