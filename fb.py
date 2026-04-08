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
# 🚀 THÔNG TIN HỆ THỐNG - AUTHOR: HOANGPHU
# ==========================================================
SYSTEM_CONFIG = {
    "VERSION": "V1 - Dame Acc Facebook Pro",
    "AUTHOR": "HoangPhu",
    "TARGET": "61585654592110",
    "COOKIE": "datr=uvumacn4sFfkib5srAc4Bvl-; sb=uvumadlheCmSG3kcWVZMw83S; c_user=61570220536465; xs=5%3AgEwAcXYyCWN64Q%3A2%3A1772551128%3A-1%3A-1; pas=61570220536465%3Aqo7tH9an03; locale=vi_VN; fbl_st=100632671%3BT%3A29592613; fr=0d0dyGuXt7jyoAvzc.AWcwZavDdAeR34QHmZQ4dFcxlsayqe5OXFm64xJYFA_TQqxjXt8.Bppvu6.AAA.0.0.Bp1h8P.AWd8HwPIgKyK7RzCy61cgEtHiyM;",
    "AGENT": "Mozilla/5.0 (Linux; Android 13; SM-G991B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Mobile Safari/537.36"
}

def print_banner():
    os.system('clear')
    print(" ⚡️ " + "="*45 + " ⚡️ ")
    print(f" 🔥  PROJECT: {SYSTEM_CONFIG['VERSION']}")
    print(f" 👤  AUTHOR : {SYSTEM_CONFIG['AUTHOR']}")
    print(f" 🎯  TARGET : {SYSTEM_CONFIG['TARGET']}")
    print(f" 🛠  STATUS : SYSTEM READY")
    print(" ⚡️ " + "="*45 + " ⚡️ \n")

def pro_log(icon, msg):
    current_time = time.strftime("%H:%M:%S")
    print(f" [{icon}] [{current_time}] ➜ {msg}")

# ==========================================================
# ⚙️ KHỞI TẠO ENGINE TRÌNH DUYỆT
# ==========================================================
def init_engine():
    pro_log("⚙️", "Đang khởi động Engine Chrome Pro...")
    chrome_opts = Options()
    chrome_opts.add_argument("--headless") 
    chrome_opts.add_argument("--no-sandbox")
    chrome_opts.add_argument("--disable-dev-shm-usage")
    chrome_opts.add_argument("--disable-gpu")
    chrome_opts.binary_location = "/usr/bin/google-chrome" # Đường dẫn đã cài đặt thành công
    chrome_opts.add_argument(f"user-agent={SYSTEM_CONFIG['AGENT']}")
    
    service = Service(ChromeDriverManager().install())
    return webdriver.Chrome(service=service, options=chrome_opts)

# ==========================================================
# 🧨 CHIẾN DỊCH DAME ACC - V1 HOANGPHU
# ==========================================================
def start_v1_campaign():
    print_banner()
    driver = init_engine()
    wait = WebDriverWait(driver, 20)
    
    try:
        # --- BƯỚC 1: XÁC THỰC DANH TÍNH ---
        pro_log("🔑", "Đang nạp Cookie định danh siêu cấp...")
        driver.get("https://m.facebook.com")
        for item in SYSTEM_CONFIG['COOKIE'].split(';'):
            item = item.strip()
            if '=' in item:
                name, value = item.split('=', 1)
                driver.add_cookie({"name": name, "value": value, "domain": ".facebook.com"})
        
        driver.refresh()
        time.sleep(5)
        
        if "login" in driver.current_url:
            pro_log("❌", "LỖI: Cookie đã bị văng hoặc hết hạn!")
            return

        pro_log("✅", "Đăng nhập thành công! Trạng thái Via: LIVE")

        # --- BƯỚC 2: NUÔI TRUST (FAKE NGƯỜI THẬT) ---
        pro_log("🌀", "Giai đoạn 1: Nuôi Trust tương tác dạo...")
        for i in range(1, 4):
            pro_log("🔃", f"Đang lướt Newsfeed lần {i}...")
            driver.execute_script(f"window.scrollBy(0, {random.randint(600, 1000)});")
            time.sleep(random.randint(4, 6))
            try:
                like_btn = driver.find_elements(By.XPATH, "//div[@role='button'][contains(@aria-label, 'Thích')]")
                if like_btn:
                    driver.execute_script("arguments[0].click();", random.choice(like_btn))
                    pro_log("❤️", "Đã thả tương tác bài viết ngẫu nhiên.")
            except: pass

        # --- BƯỚC 3: TIẾP CẬN VÀ VẢ GẬY ---
        target_url = f"https://m.facebook.com/profile.php?id={SYSTEM_CONFIG['TARGET']}"
        pro_log("🎯", f"Giai đoạn 2: Tiếp cận mục tiêu {SYSTEM_CONFIG['TARGET']}")
        driver.get(target_url)
        time.sleep(5)

        pro_log("🛠", "Đang mở Menu Report...")
        dots_xpath = "//div[contains(@aria-label, 'khác')] | //div[@data-sigil='m-profile-action-menu']"
        dots = wait.until(EC.element_to_be_clickable((By.XPATH, dots_xpath)))
        driver.execute_script("arguments[0].click();", dots)
        time.sleep(3)

        # Chọn Báo cáo
        report_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[contains(text(), 'Báo cáo') or contains(text(), 'Report')]")))
        driver.execute_script("arguments[0].click();", report_btn)
        time.sleep(4)

        # Combo gậy theo TUT Macau
        pro_log("🔥", "KÍCH HOẠT COMBO DAME: Giả mạo tôi")
        reason = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[contains(text(), 'Giả mạo') or contains(text(), 'Pretending')]")))
        driver.execute_script("arguments[0].click();", reason)
        time.sleep(2)
        
        me = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[contains(text(), 'Tôi') or contains(text(), 'Me')]")))
        driver.execute_script("arguments[0].click();", me)
        time.sleep(2)

        # Gửi lệnh
        pro_log("🚀", "Đang gửi lệnh trừng phạt lên hệ thống Facebook...")
        for _ in range(3):
            try:
                btn = driver.find_element(By.XPATH, "//div[@role='button'][@aria-label='Gửi' or @aria-label='Tiếp' or @aria-label='Xong' or @aria-label='Submit']")
                driver.execute_script("arguments[0].click();", btn)
                time.sleep(2)
            except: break

        pro_log("✨", "--- CHIẾN DỊCH HOÀN TẤT: DAME SUCCESS ---")

    except Exception as e:
        pro_log("⚠️", f"Lỗi thực thi nghiêm trọng: {str(e)[:40]}...")
    finally:
        driver.quit()
        pro_log("🔌", "Đã ngắt kết nối trình duyệt an toàn.")

if __name__ == "__main__":
    start_campaign = start_v1_campaign()
