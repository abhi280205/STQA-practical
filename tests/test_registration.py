from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE = "http://127.0.0.1:5000"

def test_password_mismatch():
    driver = webdriver.Chrome()
    try:
        driver.get(BASE + "/register")
        driver.find_element(By.ID, "name").send_keys("Test Student")
        driver.find_element(By.ID, "email").send_keys("student101@example.com")
        driver.find_element(By.ID, "password").send_keys("Test@12345")
        driver.find_element(By.ID, "confirm_password").send_keys("Wrong@123")
        driver.find_element(By.ID, "registerBtn").click()
        error = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.ID, "registerError"))
        )
        assert "Passwords do not match" in error.text
    finally:
        driver.quit()
