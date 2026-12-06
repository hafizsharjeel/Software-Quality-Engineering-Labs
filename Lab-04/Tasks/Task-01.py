import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("https://demoqa.com/alerts")

    # Trigger the simple JavaScript alert
    alert_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "alertButton"))
    )
    driver.execute_script("arguments[0].click();", alert_btn)

    # Wait until the alert exists, then switch to it
    WebDriverWait(driver, 10).until(EC.alert_is_present())
    alert = driver.switch_to.alert
    print("Alert text:", alert.text)

    time.sleep(2)  # Screenshot lene ke liye chota pause
    alert.accept()  # Click OK
    print("Alert accepted successfully.")

finally:
    driver.quit()