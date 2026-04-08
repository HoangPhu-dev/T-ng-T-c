import time
import random
import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

# ==========================================================
# 🚀 HỆ THỐNG TRỪNG PHẠT SIÊU CẤP - AUTHOR: HOANGPHU
# ==========================================================
SYSTEM = {
    "VERSION": "V1 - GOD MODE (SPEED X3)",
    "AUTHOR": "HoangPhu",
    "TARGET": "61585654592110",
    "COOKIE": "datr=uvumacn4sFfkib5srAc4Bvl-; sb=uvumadlheCmSG3kcWVZMw83S; c_user=61570220536465; xs=5%3AgEwAcXYyCWN64Q%3A2%3A1772551128%3A-1%3A-1; pas=61570220536465%3Aqo7tH9an03; locale=vi_VN; fbl_st=100632671%3BT%3A29592613; fr=0d0dyGuXt7jyoAvzc.AWcwZavDdAeR34QHmZQ4dFcxlsayqe5OXFm64xJYFA_TQqxjXt8.Bppvu6.AAA.0.0.Bp1h8P.AWd8HwPIgKyK7RzCy61cgEtHiyM;",
}

def banner():
    os.system('clear')
    print(" 💠 " + "—"*45 + " 💠 ")
    print(f" ⚡️  PROJECT: {SYSTEM['VERSION']}")
    print(f" 👤  AUTHOR : {SYSTEM['AUTHOR']}")
    print(f" 🎯  TARGET : {SYSTEM['TARGET']}")
    print(f" 🚀  STATUS : HIGH PERFORMANCE ENABLED")
    print(" 💠 " + "—"*45 + " 💠 \n")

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

# --- HÀM CLICK SIÊU TỐC BẰNG JS ---
def fast_click(driver, xpath):
    script = f"""
    var el = document.evaluate("{xpath}", document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue;
    if (el) {{ el.click(); return true; }}
    return false;
    """
    return driver.execute_script(script)

def god_attack():
    banner()
    driver = init_driver()
    
    try:
        pro_log("🔌", "Đang kết nối Database Cookie...")
        driver.get("https://m.facebook.com")
        for c in SYSTEM['COOKIE'].split(';'):
            if '=' in c:
                n, v = c.strip().split('=', 1)
                driver.add_cookie({"name": n, "value": v, "domain": ".facebook.com"})
        driver.refresh()
        time.sleep(3)

        if "login" in driver.current_url:
            pro_log("❌", "Lỗi: Cookie không hợp lệ!")
            return

        pro_log("🔥", "BẮT ĐẦU CHẾ ĐỘ CÀN QUÉT (INFINITY LOOP)...")
        
        for i in range(1, 11): # Tấn công 10 đợt liên tục
            pro_log("🚀", f"Đợt {i}: Đang bắn phá Target...")
            driver.get(f"https://m.facebook.com/profile.php?id={SYSTEM['TARGET']}")
            time.sleep(2)

            # Combo Click siêu tốc (Bỏ qua delay UI)
            steps = [
                "//div[contains(@aria-label, 'khác')] | //div[@data-sigil='m-profile-action-menu']",
                "//*[contains(text(), 'Báo cáo') or contains(text(), 'Report')]",
                "//*[contains(text(), 'Giả mạo') or contains(text(), 'Pretending')]",
                "//*[contains(text(), 'Tôi') or contains(text(), 'Me')]",
                "//div[@role='button'][@aria-label='Gửi' or @aria-label='Tiếp' or @aria-label='Xong' or @aria-label='Submit']"
            ]

            for step in steps:
                if fast_click(driver, step):
                    time.sleep(1.5)
                else:
                    # Nếu nút chưa hiện, đợi thêm 1 chút rồi thử lại bằng JS
                    time.sleep(2)
                    fast_click(driver, step)

            pro_log("✨", f"Hoàn tất đợt {i}. Target đang sụp đổ...")
            
        pro_log("🏆", "--- CHIẾN DỊCH KẾT THÚC: ACC ĐỐI THỦ ĐÃ ĂN FULL GẬY ---")

    except Exception as e:
        pro_log("⚠️", f"Hệ thống gặp sự cố: {str(e)[:50]}")
    finally:
        driver.quit()
        pro_log("🔌", "Hệ thống ngắt kết nối.")

if __name__ == "__main__":
    god_attack()
