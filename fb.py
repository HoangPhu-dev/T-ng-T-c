import time
import random
import sys
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

# --- THÔNG TIN TÀI KHOẢN & MỤC TIÊU ---
# Cookie trích xuất từ hình ảnh xác thực của bạn
USER_COOKIE = "datr=uvumacn4sFfkib5srAc4Bvl-; sb=uvumadlheCmSG3kcWVZMw83S; c_user=61570220536465; xs=5%3AgEwAcXYyCWN64Q%3A2%3A1772551128%3A-1%3A-1; pas=61570220536465%3Aqo7tH9an03; locale=vi_VN; fbl_st=100632671%3BT%3A29592613; fr=0d0dyGuXt7jyoAvzc.AWcwZavDdAeR34QHmZQ4dFcxlsayqe5OXFm64xJYFA_TQqxjXt8.Bppvu6.AAA.0.0.Bp1h8P.AWd8HwPIgKyK7RzCy61cgEtHiyM;"

# URL NẠN NHÂN ĐÃ THAY ĐỔI THEO YÊU CẦU
TARGET_URL = "https://m.facebook.com/profile.php?id=61585654592110" 

def setup_browser():
    chrome_options = Options()
    chrome_options.add_argument("--headless") # Chạy ẩn danh trên Codespace
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    
    # Giả lập User-Agent Mobile để khớp với giao diện m.facebook.com
    ua = "Mozilla/5.0 (Linux; Android 13; SM-A546B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Mobile Safari/537.36"
    chrome_options.add_argument(f"user-agent={ua}")
    
    service = Service(ChromeDriverManager().install())
    return webdriver.Chrome(service=service, options=chrome_options)

def live_log(msg):
    print(f"[{time.strftime('%H:%M:%S')}] {msg}")

def run_campaign():
    driver = setup_browser()
    live_log("🚀 Khởi động chiến dịch trên Codespaces...")
    
    try:
        # Bước 1: Đăng nhập bằng Cookie
        driver.get("https://m.facebook.com")
        time.sleep(2)
        
        live_log("📥 Đang nạp Cookie định danh...")
        for item in USER_COOKIE.split(';'):
            item = item.strip()
            if '=' in item:
                name, value = item.split('=', 1)
                try:
                    driver.add_cookie({"name": name, "value": value, "domain": ".facebook.com"})
                except: pass

        driver.refresh()
        time.sleep(5)

        if "login" in driver.current_url:
            live_log("❌ LỖI: Cookie không khả dụng hoặc đã hết hạn.")
            return

        live_log("✅ Đăng nhập thành công. Bắt đầu giai đoạn TƯƠNG TÁC NUÔI TRUST...")

        # --- GIAI ĐOẠN 1: TƯƠNG TÁC DẠO (FLOW NGƯỜI THẬT) ---
        for i in range(1, 4):
            live_log(f"Lướt Newsfeed lần {i}...")
            driver.execute_script(f"window.scrollBy(0, {random.randint(600, 1100)});")
            time.sleep(random.randint(5, 10))
            
            try:
                # Thử tìm nút Like ngẫu nhiên
                likes = driver.find_elements(By.XPATH, "//div[@role='button'][contains(@aria-label, 'Thích')]")
                if likes and random.random() > 0.4:
                    driver.execute_script("arguments[0].click();", random.choice(likes))
                    live_log("👍 Đã thả tương tác bài viết ngẫu nhiên.")
            except: pass

        live_log("Kiểm tra thông báo và trang cá nhân...")
        driver.get("https://m.facebook.com/notifications")
        time.sleep(5)
        driver.get("https://m.facebook.com/me")
        time.sleep(5)

        # --- GIAI ĐOẠN 2: DAME THEO TUT MACAU ---
        live_log(f"🎯 TIẾN HÀNH TIẾP CẬN MỤC TIÊU: {TARGET_URL}")
        driver.get(TARGET_URL)
        time.sleep(6)

        try:
            # 1. Mở menu báo cáo
            dots = driver.find_element(By.XPATH, "//div[@aria-label='Xem tùy chọn' or contains(@aria-label, 'khác')]")
            driver.execute_script("arguments[0].click();", dots)
            time.sleep(2)
            
            report = driver.find_element(By.XPATH, "//span[contains(text(), 'Báo cáo') or contains(text(), 'Report')]")
            driver.execute_script("arguments[0].click();", report)
            time.sleep(4)
            
            # 2. Chọn lý do Giả mạo tôi (Dựa trên độ cổ của acc bạn 01/2025)
            live_log("🔥 Đang gửi gậy: GIẢ MẠO CHÍNH CHỦ...")
            reason = driver.find_element(By.XPATH, "//*[contains(text(), 'Giả mạo') or contains(text(), 'Pretending')]")
            driver.execute_script("arguments[0].click();", reason)
            time.sleep(2)
            
            me = driver.find_element(By.XPATH, "//*[contains(text(), 'Tôi') or contains(text(), 'Me')]")
            driver.execute_script("arguments[0].click();", me)
            time.sleep(3)
            
            # 3. Hoàn tất các bước xác nhận
            for _ in range(3):
                try:
                    submit = driver.find_element(By.XPATH, "//div[@role='button'][@aria-label='Gửi' or @aria-label='Tiếp' or @aria-label='Xong' or @aria-label='Submit']")
                    driver.execute_script("arguments[0].click();", submit)
                    time.sleep(2)
                except: break
            
            live_log("🏁 HOÀN TẤT: Đã gửi báo cáo theo đúng kịch bản TUT.")
            
        except Exception as e:
            live_log(f"⚠️ Không thể thực hiện các bước report tự động: {e}")

    finally:
        driver.quit()
        live_log("Đã đóng trình duyệt. Kết thúc phiên làm việc.")

if __name__ == "__main__":
    run_campaign()
