import os
import time
from selenium import webdriver

output_dir = "Lab-06/Output/screenshots"
os.makedirs(output_dir, exist_ok=True)

websites = [
    ("wikipedia", "https://www.wikipedia.org"),
    ("python", "https://www.python.org"),
    ("example", "https://example.com"),
]

driver = webdriver.Chrome()
driver.maximize_window()

try:
    for name, url in websites:
        driver.get(url)
        time.sleep(2)
        file_path = f"{output_dir}/task-01-{name}.png"
        driver.save_screenshot(file_path)
        print(f"Saved browser screenshot: {file_path}")
finally:
    driver.quit()