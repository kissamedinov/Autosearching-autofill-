from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
import time
import os

driver_path = os.path.join(os.getcwd(), "drivers", "chromedriver.exe")
service = Service(driver_path)
driver = webdriver.Chrome(service=service)

driver.get("https://the-internet.herokuapp.com/login")
time.sleep(3)

# username
username = driver.find_element(By.CSS_SELECTOR, "#username")
username.send_keys("tomsmith")

# password
password = driver.find_element(By.CSS_SELECTOR, "#password")
password.send_keys("SuperSecretPassword!")

# XPath – login button
login_button = driver.find_element(By.XPATH, "//button[@type='submit']")
login_button.click()

time.sleep(3)

# XPath – logout
logout_button = driver.find_element(By.XPATH, "//a[contains(text(),'Logout')]")
logout_button.click()

time.sleep(3)

driver.quit()
