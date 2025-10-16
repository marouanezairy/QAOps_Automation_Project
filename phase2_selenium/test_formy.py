from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import pytest

def test_form_submission():
    driver = webdriver.Chrome()
    driver.get("https://formy-project.herokuapp.com/form")

    driver.find_element(By.ID, "first-name").send_keys("Marwan")
    driver.find_element(By.ID, "last-name").send_keys("Zairy")
    driver.find_element(By.CSS_SELECTOR, ".btn-primary").click()

    # Capture d'écran
    driver.save_screenshot("resultat_test.png")

    time.sleep(2)
    driver.quit()
