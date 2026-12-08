from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE = "http://127.0.0.1:5000"

def test_valid_login():
    driver = webdriver.Chrome()
    try:
        driver.get(BASE + "/login")
        driver.find_element(By.ID, "email").send_keys("student@example.com")
        driver.find_element(By.ID, "password").send_keys("Test@12345")
        driver.find_element(By.ID, "loginBtn").click()
        WebDriverWait(driver, 10).until(EC.url_contains("/home"))
        assert "/home" in driver.current_url
    finally:
        driver.quit()

def test_invalid_password():
    driver = webdriver.Chrome()
    try:
        driver.get(BASE + "/login")
        driver.find_element(By.ID, "email").send_keys("student@example.com")
        driver.find_element(By.ID, "password").send_keys("Wrong@123")
        driver.find_element(By.ID, "loginBtn").click()
        error = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.ID, "loginError"))
        )
        assert "Invalid email or password" in error.text
    finally:
        driver.quit()
