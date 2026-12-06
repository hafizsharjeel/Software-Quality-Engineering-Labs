import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("https://demoqa.com/dynamic-properties")
    wait = WebDriverWait(driver, 15)

    # 1. Wait until 'enableAfter' button becomes clickable (after 5 seconds)
    enable_btn = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )
    driver.execute_script("arguments[0].click();", enable_btn)
    print("1. 'enableAfter' button clicked after becoming clickable.")

    # 2. Wait until 'colorChange' element is visible
    color_elem = wait.until(
        EC.visibility_of_element_located((By.ID, "colorChange"))
    )
    print("2. 'colorChange' element visible:", color_elem.text)

    # 3. Wait until 'visibleAfter' button becomes visible and clickable
    visible_btn = wait.until(
        EC.element_to_be_clickable((By.ID, "visibleAfter"))
    )
    driver.execute_script("arguments[0].click();", visible_btn)
    print("3. 'visibleAfter' button appeared and clicked:", visible_btn.text)

    time.sleep(2)

finally:
    driver.quit()