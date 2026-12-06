import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("https://demoqa.com/alerts")

    # Trigger prompt dialog (Note: DemoQA uses ID 'promtButton')
    prompt_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "promtButton"))
    )
    driver.execute_script("arguments[0].click();", prompt_btn)

    # Switch to prompt, enter your name, and accept
    WebDriverWait(driver, 10).until(EC.alert_is_present())
    prompt = driver.switch_to.alert
    print("Prompt message:", prompt.text)

    prompt.send_keys("Sarjeel Ahmed Shakil")
    time.sleep(2)
    prompt.accept()

    # Verify response text on the webpage
    result = driver.find_element(By.ID, "promptResult")
    print("Prompt response:", result.text)
    assert "Sarjeel Ahmed Shakil" in result.text
    print("Verification Passed: Name appears in response text.")
    time.sleep(2)

finally:
    driver.quit()