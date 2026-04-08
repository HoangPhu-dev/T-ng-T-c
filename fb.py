import time
import random
import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

# ==========================================================
# 🚀 HỆ THỐNG TRỪNG PHẠT CUỐI CÙNG - AUTHOR: HOANGPHU
# ==========================================================
SYSTEM = {
    "VERSION": "V1 - ULTRA FINAL (CHECK DIE)",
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
    print(f" 🛡️  STATUS : ANTI-REPORT BYPASS ENABLED")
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
    script = f"""
    var el = document.evaluate("{xpath}", document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue;
    if (el) {{ el.click(); return true; }}
    return false;
    """
    return driver.execute_script(script)

def check_target_status(driver):
    """ Kiểm tra xem acc nạn nhân còn sống hay đã bay màu """
    page_source = driver.page_source.lower()
    # Các dấu hiệu cho thấy acc đã bay hoặc bị khóa
    die_keywords = [
        "nội dung này hiện không hiển thị",
        "this content isn't available",
        "trang này không tồn tại",
        "page not found",
        "hồ sơ này đã bị khóa",
        "locked their profile"
    ]
    for keyword in die_keywords:
        if keyword in page_source:
            return "DIE"
    return "LIVE"

def run_attack():
    banner()
    # Nhập số lần lặp trực tiếp từ Console
    try:
        loop_count = int(input(" [?] Nhập số lần Report muốn lặp lại: "))
    except:
        loop_count = 10
        pro_log("⚠️", "Dữ liệu sai, mặc định chạy 10 lần.")

    driver = init_driver()
    
    try:
        pro_log("🔌", "Đang nạp Cookie định danh...")
        driver.get("https://m.facebook.com")
        for c in SYSTEM['COOKIE'].split(';'):
            if '=' in c:
                n, v = c.strip().split('=', 1)
                driver.add_cookie({"name": n, "value": v, "domain": ".facebook.com"})
        driver.refresh()
        time.sleep(3)

        pro_log("🔥", f"BẮT ĐẦU CHIẾN DỊCH {loop_count} LẦN BẮN PHÁ...")
        
        for i in range(1, loop_count + 1):
            pro_log("🚀", f"Đợt {i}/{loop_count}: Đang kiểm tra trạng thái Target...")
            driver.get(f"https://m.facebook.com/profile.php?id={SYSTEM['TARGET']}")
            time.sleep(3)

            # --- CHECK LIVE/DIE ---
            status = check_target_status(driver)
            if status == "DIE":
                pro_log("🏆", "MỤC TIÊU ĐÃ BAY MÀU HOẶC KHÓA TRANG CÁ NHÂN!")
                pro_log("🏆", "MISSION ACCOMPLISHED! DỪNG TẤN CÔNG.")
                break
            else:
                pro_log("⚠️", "Target vẫn còn sống. Tiếp tục vả gậy...")

            # --- THỰC HIỆN REPORT ---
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
                    time.sleep(2)
                    fast_click(driver, step)

            pro_log("✨", f"Xong đợt {i}. Đang chờ AI Facebook phản hồi...")
            time.sleep(random.randint(5, 8)) # Nghỉ ngắn để tránh bị chặn spam

    except Exception as e:
        pro_log("❌", f"Lỗi: {str(e)[:50]}")
    finally:
        driver.quit()
        pro_log("🔌", "Hệ thống ngắt kết nối an toàn.")

if __name__ == "__main__":
    run_attack()
