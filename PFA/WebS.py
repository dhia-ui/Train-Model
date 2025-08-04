import os
import time
import hashlib
import requests
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from webdriver_manager.chrome import ChromeDriverManager

options = webdriver.ChromeOptions()
options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")
options.add_argument("--disable-blink-features=AutomationControlled")


service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=options)

url = "https://www.google.com/search?sxsrf=AE3TifP06kJgAOOuuXEG6Vp_N4k__dHphw:1753799237650&udm=2&q=dog+photo"
driver.get(url)

for _ in range(5):
    driver.find_element(By.TAG_NAME, 'body').send_keys(Keys.END)
    time.sleep(2)

time.sleep(3)

images = driver.find_elements(By.CSS_SELECTOR, '.YQ4gaf')

os.makedirs('tea', exist_ok=True)

for idx, img in enumerate(images):
    try:
        image_url = img.get_attribute('src') or img.get_attribute('data-src')
        
        if not image_url or not image_url.startswith('http'):
            print(f"Skipping image {idx + 1}: Invalid URL")
            continue
        
        filename = hashlib.md5(image_url.encode()).hexdigest() + '.jpg'
        filepath = os.path.join('tea', filename)
        
        response = requests.get(image_url, timeout=10)
        if response.status_code == 200:
            with open(filepath, 'wb') as f:
                f.write(response.content)
            print(f"Downloaded: {filename}")
        else:
            print(f"Failed to download image {idx + 1}: Status code {response.status_code}")
    except Exception as e:
        print(f"Error downloading image {idx + 1}: {str(e)}")



driver.quit()