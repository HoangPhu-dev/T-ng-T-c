import time
import random
import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

# ==========================================================
# 🚀 HỆ THỐNG TRỪNG PHẠT PRO - AUTHOR: HOANGPHU
# ==========================================================
SYSTEM = {
    "VERSION": "V1 - TOOL DAME ACC FACEBOOK ",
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
    print(f" 🔥  METHOD : SEQUENCE ATTACK (PRO)")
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

def fast_click(driver, xpath):
    # Ép trình duyệt click trực tiếp vào thành phần bằng JS để tăng tốc
    script = f"""
    var el = document.evaluate("{xpath}", document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue;
    if (el) {{ el.click(); return true; }}
    return false;
    """
    return driver.execute_script(script)

def check_die(driver):
    source = driver.page_source.lower()
    if "nội dung này hiện không hiển thị" in source or "locked their profile" in source:
        return True
    return False

def start_pro_attack():
    banner()
    try:
        loop = int(input(" [+] Số lần Report lặp lại: "))
    except:
        loop = 5
        pro_log("⚠️", "Dữ liệu sai, mặc định chạy 5 lần.")

    driver = init_driver()
    
    try:
        pro_log("🔌", "Đang nạp Cookie xác thực hệ thống...")
        driver.get("https://m.facebook.com")
        for c in SYSTEM['COOKIE'].split(';'):
            if '=' in c:
                n, v = c.strip().split('=', 1)
                driver.add_cookie({"name": n, "value": v, "domain": ".facebook.com"})
        driver.refresh()
        time.sleep(3)

        for i in range(1, loop + 1):
            pro_log("🚀", f"BẮT ĐẦU ĐỢT {i}: Truy cập mục tiêu...")
            driver.get(f"https://m.facebook.com/profile.php?id={SYSTEM['TARGET']}")
            time.sleep(3)

            if check_die(driver):
                pro_log("🏆", "MỤC TIÊU ĐÃ BAY MÀU HOẶC KHÓA TRANG! DỪNG TOOL.")
                break

            # --- THỰC THI THEO THỨ TỰ CỦA BẠN ---
            pro_log("🔥", "Đang thực thi chuỗi lệnh trừng phạt...")
            
            # 1. Báo cáo trang cá nhân (Nút 3 chấm)
            fast_click(driver, "//div[contains(@aria-label, 'khác')] | //div[@data-sigil='m-profile-action-menu']")
            time.sleep(1.5)
            
            # 2. Trang cá nhân giả (Báo cáo -> Tài khoản giả mạo)
            fast_click(driver, "//*[contains(text(), 'Báo cáo') or contains(text(), 'Report')]")
            time.sleep(2.5)
            fast_click(driver, "//*[contains(text(), 'Giả mạo') or contains(text(), 'Pretending')]")
            time.sleep(1.5)
            
            # 3. Tôi
            fast_click(driver, "//*[contains(text(), 'Tôi') or contains(text(), 'Me')]")
            time.sleep(1.5)
            
            # 4. Gửi -> Tiếp -> Xong (Vòng lặp click cho đến khi thoát menu)
            buttons = ["Gửi", "Tiếp", "Xong", "Submit", "Next", "Done"]
            for btn_name in buttons:
                xpath = f"//div[@role='button'][contains(@aria-label, '{btn_name}')] | //*[text()='{btn_name}']"
                if fast_click(driver, xpath):
                    time.sleep(2)

            pro_log("✨", f"Đợt {i} hoàn tất. Đang chờ AI quét...")
            time.sleep(5)

    except Exception as e:
        pro_log("❌", f"Lỗi hệ thống: {str(e)[:50]}")
    finally:
        driver.quit()
        pro_log("🔌", "Đã đóng kết nối an toàn.")

if __name__ == "__main__":
    start_pro_attack()
