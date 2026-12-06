import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# --- Part 1: Implicit Wait Timing ---
driver1 = webdriver.Chrome()
try:
    driver1.implicitly_wait(10)
    driver1.get("https://demoqa.com/dynamic-properties")

    start_implicit = time.time()
    btn_implicit = driver1.find_element(By.ID, "visibleAfter")
    end_implicit = time.time()

    print(f"[Implicit Wait] Located '{btn_implicit.text}' in {end_implicit - start_implicit:.2f} seconds.")
finally:
    driver1.quit()

# --- Part 2: Explicit Wait Timing ---
driver2 = webdriver.Chrome()
try:
    driver2.get("https://demoqa.com/dynamic-properties")
    wait = WebDriverWait(driver2, 10)

    start_explicit = time.time()
    btn_explicit = wait.until(EC.element_to_be_clickable((By.ID, "visibleAfter")))
    end_explicit = time.time()

    print(f"[Explicit Wait] Located & clickable '{btn_explicit.text}' in {end_explicit - start_explicit:.2f} seconds.")
finally:
    driver2.quit()