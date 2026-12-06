import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("https://demoqa.com/alerts")

    # Trigger confirm dialog
    confirm_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "confirmButton"))
    )
    driver.execute_script("arguments[0].click();", confirm_btn)

    # Switch to confirm alert and dismiss it
    WebDriverWait(driver, 10).until(EC.alert_is_present())
    confirm = driver.switch_to.alert
    print("Confirm text:", confirm.text)

    time.sleep(2)
    confirm.dismiss()  # Click Cancel

    # Capture and print the result text shown on the page
    result = driver.find_element(By.ID, "confirmResult")
    print("Page result:", result.text)
    time.sleep(2)

finally:
    driver.quit()