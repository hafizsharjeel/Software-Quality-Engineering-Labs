from datetime import datetime
import os
import time
import unittest
from selenium import webdriver


class ScreenshotOnFailureTest(unittest.TestCase):

    def setUp(self):
        self.output_dir = "Lab-06/Output/screenshots"
        os.makedirs(self.output_dir, exist_ok=True)
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()

    def capture_failure_screenshot(self, test_name):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        file_path = f"{self.output_dir}/task-03-fail_{test_name}_{timestamp}.png"
        self.driver.save_screenshot(file_path)
        print(f"\n[FAILURE EVIDENCE] Saved timestamped screenshot: {file_path}")

    def test_01_valid_title(self):
        try:
            self.driver.get("https://www.wikipedia.org")
            time.sleep(1)
            self.assertIn("Wikipedia", self.driver.title)
        except AssertionError:
            self.capture_failure_screenshot("test_01_valid_title")
            raise

    def test_02_intentional_failure(self):
        try:
            self.driver.get("https://www.wikipedia.org")
            time.sleep(1)
            # Intentional wrong assertion to trigger failure screenshot
            self.assertIn("WrongPageTitle", self.driver.title)
        except AssertionError:
            self.capture_failure_screenshot("test_02_intentional_failure")
            raise

    def tearDown(self):
        self.driver.quit()


if __name__ == "__main__":
    unittest.main()