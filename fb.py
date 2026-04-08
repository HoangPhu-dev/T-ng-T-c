import time
import random
import sys
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

# --- THÔNG TIN TÀI KHOẢN (NUÔI 1-1) ---
# Cookie trích xuất từ hình ảnh DevTools của bạn
USER_COOKIE = "datr=uvumacn4sFfkib5srAc4Bvl-; sb=uvumadlheCmSG3kcWVZMw83S; c_user=61570220536465; xs=5%3AgEwAcXYyCWN64Q%3A2%3A1772551128%3A-1%3A-1; pas=61570220536465%3Aqo7tH9an03; vpd=v1%3B758x400x2.700000047683716; ps_l=1; ps_n=1; locale=vi_VN; wl_cbv=v2%3Bclient_version%3A3137%3Btimestamp%3A1775556824; fbl_st=100632671%3BT%3A29592613; dpr=2.9685065746307373; wd=891x1689; fr=0d0dyGuXt7jyoAvzc.AWcwZavDdAeR34QHmZQ4dFcxlsayqe5OXFm64xJYFA_TQqxjXt8.Bppvu6.AAA.0.0.Bp1h8P.AWd8HwPIgKyK7RzCy61cgEtHiyM; presence=C%7B%22t3%22%3A%5B%5D%2C%22utc3%22%3A1775640359996%2C%22v%22%3A1%7D"

TARGET_URL = "URL_FACEBOOK_CỦA_MỤC_TIÊU" # Thay link nạn nhân vào đây (Ưu tiên link mobile m.facebook.com)

def setup_browser():
    chrome_options = Options()
    # Chạy ẩn danh (Headless) cho Codespaces
    chrome_options.add_argument("--headless") 
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    
    # Giả lập thiết bị Mobile để giao diện report chuẩn nhất
    # User-Agent mobile giống TUT
    chrome_options.add_argument(f"user-agent=Mozilla/5.0 (Linux; Android 13; SM-G991B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Mobile Safari/537.36")
    chrome_options.add_argument("--window-size=360,800")
    
    service = Service(ChromeDriverManager().install())
    return webdriver.Chrome(service=service, options=chrome_options)

def login_with_cookie(driver, cookie_str):
    print("[*] Đang nạp Cookie vào trình duyệt...")
    driver.get("https://m.facebook.com")
    for part in cookie_str.split(';'):
        if '=' in part:
            name, value = part.strip().split('=', 1)
            driver.add_cookie({"name": name, "value": value, "domain": ".facebook.com"})
    driver.refresh()
    time.sleep(3)
    if "checkpoint" in driver.current_url:
        print("[!] Tài khoản bị Checkpoint. Cần xác minh thủ công!")
        sys.exit()
    print("[SUCCESS] Đăng nhập thành công!")

def interaction_stage(driver):
    """Giai đoạn 1: Tương tác nuôi acc trước khi tố cáo"""
    print("[== GIAI ĐOẠN 1: TƯƠNG TÁC NUÔI TRUST ==]")
    # 1. Lướt Newsfeed và Like dạo
    for i in range(random.randint(3, 5)):
        driver.execute_script(f"window.scrollBy(0, {random.randint(400, 700)});")
        print(f"[*] Đang lướt Newsfeed... (Vòng {i+1})")
        time.sleep(random.randint(3, 6))
        
        # Tỷ lệ 50% Like bài viết gặp được
        if random.random() > 0.5:
            try:
                # Nút Like trên giao diện Mobile
                like_btns = driver.find_elements(By.XPATH, "//div[@role='button'][contains(@aria-label, 'Thích')]")
                if like_btns:
                    driver.execute_script("arguments[0].click();", random.choice(like_btns))
                    print("[+] Đã Like dạo 1 bài viết.")
            except: pass

    # 2. Vào xem thông báo
    print("[*] Kiểm tra thông báo...")
    driver.get("https://m.facebook.com/notifications")
    time.sleep(5)

    # 3. Vào xem Profile chính mình (để AI xác nhận thông tin mới đổi)
    print("[*] Kiểm tra lại Profile chính mình...")
    driver.get("https://m.facebook.com/me")
    time.sleep(8)
    print("[SUCCESS] Hoàn thành giai đoạn tương tác dạo.")

def report_dame_tut_stage(driver):
    """Giai đoạn 2: Tiến hành tố cáo theo đúng kịch bản TUT"""
    print("[== GIAI ĐOẠN 2: DAME MỤC TIÊU THEO TUT ==]")
    driver.get(TARGET_URL)
    time.sleep(4)
    print(f"[*] Tiếp cận mục tiêu: {TARGET_URL}")

    try:
        # 1. Báo cáo Giả mạo tôi (Phản ánh TUT "Giả mạo tôi/người tôi biết")
        print("[*] Gửi gậy 'Giả mạo tôi'...")
        dots = driver.find_element(By.XPATH, "//div[@aria-label='Xem tùy chọn' or @aria-label='See options' or contains(@aria-label, 'khác')]")
        driver.execute_script("arguments[0].click();", dots)
        time.sleep(2)
        btn_report = driver.find_element(By.XPATH, "//span[contains(text(), 'Báo cáo') or contains(text(), 'Report')]")
        driver.execute_script("arguments[0].click();", btn_report)
        time.sleep(3)
        reason_pretending = driver.find_element(By.XPATH, "//span[contains(text(), 'Giả mạo') or contains(text(), 'Pretending')]")
        driver.execute_script("arguments[0].click();", reason_pretending)
        time.sleep(2)
        option_me = driver.find_element(By.XPATH, "//span[contains(text(), 'Tôi') or contains(text(), 'Me')]")
        driver.execute_script("arguments[0].click();", option_me)
        time.sleep(2)
        for _ in range(2):
            try:
                submit = driver.find_element(By.XPATH, "//div[@role='button'][@aria-label='Gửi' or @aria-label='Tiếp' or @aria-label='Submit']")
                driver.execute_script("arguments[0].click();", submit)
                time.sleep(2)
            except: break
        print("[+] Đã gửi gậy 'Giả mạo tôi'!")
        
        # Nghỉ giả lập người thật suy nghĩ
        time.sleep(random.randint(15, 25))
        
        # 2. Báo cáo Tài khoản giả mạo (TUT "thông tin sai sự thật")
        print("[*] Bồi thêm gậy 'Tài khoản giả mạo'...")
        driver.refresh() # Làm mới trang để reset menu report
        time.sleep(3)
        dots = driver.find_element(By.XPATH, "//div[@aria-label='Xem tùy chọn' or @aria-label='See options']")
        driver.execute_script("arguments[0].click();", dots)
        time.sleep(2)
        btn_report = driver.find_element(By.XPATH, "//span[contains(text(), 'Báo cáo') or contains(text(), 'Report')]")
        driver.execute_script("arguments[0].click();", btn_report)
        time.sleep(3)
        reason_fake_acc = driver.find_element(By.XPATH, "//span[contains(text(), 'Tài khoản giả mạo') or contains(text(), 'Fake account')]")
        driver.execute_script("arguments[0].click();", reason_fake_acc)
        time.sleep(2)
        for _ in range(3):
            try:
                submit = driver.find_element(By.XPATH, "//div[@role='button'][@aria-label='Gửi' or @aria-label='Xong' or @aria-label='Done']")
                driver.execute_script("arguments[0].click();", submit)
                time.sleep(2)
            except: break
        print("[+] Đã gửi gậy 'Tài khoản giả mạo'!")

        # 3. Báo cáo Ảnh đại diện/Ảnh bìa (TUT "report bài đăng + avatar")
        print("[*] Tấn công trực tiếp vào Ảnh đại diện (để dính FAQ 180)...")
        # Tìm link ảnh đại diện (phản ánh XPATH của TUT)
        try:
            profile_pic = driver.find_element(By.XPATH, "//a[contains(@href, 'profile_picture')]")
            driver.execute_script("arguments[0].click();", profile_pic)
            time.sleep(3)
            # Chọn 'Báo cáo ảnh' -> 'Ảnh khỏa thân' or 'Bạo lực' -> Gửi
            dots = driver.find_element(By.XPATH, "//div[@aria-label='Xem tùy chọn' or @aria-label='See options']")
            driver.execute_script("arguments[0].click();", dots)
            time.sleep(2)
            btn_report_photo = driver.find_element(By.XPATH, "//span[contains(text(), 'Báo cáo') or contains(text(), 'Report')]")
            driver.execute_script("arguments[0].click();", btn_report_photo)
            time.sleep(3)
            reason_nudity = driver.find_element(By.XPATH, "//span[contains(text(), 'khỏa thân') or contains(text(), 'Nudity')]")
            driver.execute_script("arguments[0].click();", reason_nudity)
            time.sleep(2)
            for _ in range(2):
                try:
                    submit = driver.find_element(By.XPATH, "//div[@role='button'][@aria-label='Gửi' or @aria-label='Submit']")
                    driver.execute_script("arguments[0].click();", submit)
                    time.sleep(2)
                except: break
            print("[SUCCESS] Đã 'vả' combo gậy FAQ 180 (Giả mạo + 18+) thành công!")
        except:
            print("[-] Không tìm thấy gậy ảnh đại diện. Có thể mục tiêu ẩn hoặc acc bạn bị văng.")

    except Exception as e:
        print(f"[-] Lỗi kỹ thuật khi Dame: {e}")

def main():
    driver = setup_browser()
    try:
        login_with_cookie(driver, USER_COOKIE)
        
        # BƯỚC 1: TƯƠNG TÁC TRƯỚC (QUAN TRỌNG)
        interaction_stage(driver)
        
        # NGHỈ: Để AI Facebook cập nhật thông tin acc mới nuôi
        print("[*] Ngâm acc 30 giây trước khi Dame mục tiêu...")
        time.sleep(30)
        
        # BƯỚC 2: DAME THEO TUT SAU
        report_dame_tut_stage(driver)
        
    finally:
        print("[*] Đã đóng trình duyệt.")
        driver.quit()

if __name__ == "__main__":
    main()
