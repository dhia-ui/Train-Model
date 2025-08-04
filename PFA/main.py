import os
import time
import hashlib
import requests
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import WebDriverException
from webdriver_manager.chrome import ChromeDriverManager  

# Configuration
SEARCH_TERM = "coca cola canette"
OUTPUT_FOLDER = "Coca"
BASE_URL = "https://www.shutterstock.com/"
WAIT_TIMEOUT = 20  # Increased timeout for slow connections
HEADLESS = False
MAX_RETRIES = 3
REQUEST_DELAY = 1.5  # More conservative delay

def configure_driver():
    """Set up ChromeDriver with stability options"""
    options = webdriver.ChromeOptions()
    if HEADLESS:
        options.add_argument("--headless=new")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--log-level=3")
    options.add_argument("--window-size=1920,1080")

    service = Service(ChromeDriverManager().install())
    return webdriver.Chrome(service=service, options=options)

def scroll_to_bottom(driver):
    """Gradual scrolling with position validation"""
    scroll_pause = 2
    last_height = driver.execute_script("return document.body.scrollHeight")
    retries = 0
    
    while retries < 3:
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(scroll_pause)
        new_height = driver.execute_script("return document.body.scrollHeight")
        
        if new_height == last_height:
            retries += 1
            time.sleep(scroll_pause * 2)
        else:
            retries = 0
            last_height = new_height

def safe_download(img_url, filename, session):
    """Robust download with retry mechanism"""
    for attempt in range(MAX_RETRIES):
        try:
            response = session.get(img_url, stream=True, timeout=15)
            response.raise_for_status()
            
            with open(filename, "wb") as f:
                for chunk in response.iter_content(chunk_size=8192):
                    if chunk:  # Filter out keep-alive chunks
                        f.write(chunk)
            return True
        except Exception as e:
            print(f"Attempt {attempt + 1} failed: {str(e)}")
            time.sleep(2 ** attempt)  # Exponential backoff
    return False

def main():
    # Initialize browser
    driver = configure_driver()
    session = requests.Session()
    session.headers.update({
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    })

    try:
        os.makedirs(OUTPUT_FOLDER, exist_ok=True)

        # Navigate and search
        driver.get(BASE_URL)
        WebDriverWait(driver, WAIT_TIMEOUT).until(
            EC.presence_of_element_located((By.TAG_NAME, "body"))
        )

        search_box = WebDriverWait(driver, WAIT_TIMEOUT).until(
            EC.element_to_be_clickable((By.NAME, "term"))
        )
        search_box.send_keys(SEARCH_TERM + Keys.ENTER)

        # Wait for content stabilization
        WebDriverWait(driver, WAIT_TIMEOUT).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "figure img"))
        )

        # Gradual scrolling
        scroll_to_bottom(driver)

        # Collect images
        image_elements = WebDriverWait(driver, WAIT_TIMEOUT).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, "figure img"))
        )

        # Process images
        for idx, img in enumerate(image_elements, 1):
            try:
                img_url = img.get_attribute("src") or img.get_attribute("data-src")
                if not img_url or not img_url.startswith(('http', 'https')):
                    continue

                # Generate unique filename
                url_hash = hashlib.sha256(img_url.encode()).hexdigest()[:16]
                filename = os.path.join(OUTPUT_FOLDER, f"{url_hash}_{int(time.time())}.jpg")

                if safe_download(img_url, filename, session):
                    print(f"Saved: {filename}")
                else:
                    print(f"Failed: {img_url}")

                time.sleep(REQUEST_DELAY)

            except Exception as e:
                print(f"Image {idx} error: {str(e)}")

    except WebDriverException as e:
        print(f"Browser error: {str(e)}")
    finally:
        driver.quit()
        session.close()
        print("Cleanup completed")

if __name__ == "__main__":
    main()
