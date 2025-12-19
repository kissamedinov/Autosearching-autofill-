from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os
driver_path = os.path.join(os.getcwd(), "drivers", "chromedriver.exe")
service = Service(driver_path)
driver = webdriver.Chrome(service=service)
wait = WebDriverWait(driver, 20)

print("SEARCH TEST STARTED")

# Open BlazeDemo
driver.get("https://blazedemo.com")
wait.until(EC.title_contains("BlazeDemo"))

# Select departure city (CSS selector)
from_city = wait.until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "select[name='fromPort']"))
)
from_city.send_keys("Boston")

# Select destination city (CSS selector)
to_city = wait.until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "select[name='toPort']"))
)
to_city.send_keys("London")

# Click Find Flights (XPath)
search_button = driver.find_element(By.XPATH, "//input[@type='submit']")
search_button.click()

# CHECKPOINT – search results page
wait.until(EC.title_contains("reserve"))
assert "Flights from Boston to London" in driver.page_source

print("Search results displayed successfully")

time.sleep(3)
