import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

output_dir = "Lab-06/Output/screenshots"
os.makedirs(output_dir, exist_ok=True)

driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("https://www.python.org")
    time.sleep(2)

    # Locate the header section element
    header_element = driver.find_element(By.TAG_NAME, "header")
    file_path = f"{output_dir}/task-02-header.png"
    header_element.screenshot(file_path)
    print(f"Saved header element screenshot: {file_path}")
finally:
    driver.quit()