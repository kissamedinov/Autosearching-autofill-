from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os
driver_path = os.path.join(os.getcwd(), "drivers", "chromedriver.exe")
service = Service(driver_path)
driver = webdriver.Chrome(service=service)
wait = WebDriverWait(driver, 60)

print("TEST STARTED")
driver.get("https://www.aviasales.kz/")
time.sleep(7)

# 2. FROM city — Almaty
from_input = wait.until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "input[placeholder]"))
)
from_input.click()
from_input.send_keys(Keys.CONTROL + "a", Keys.DELETE)
from_input.send_keys("Almaty")
time.sleep(2)
from_input.send_keys(Keys.ENTER)

# 3. TO city - Astana
to_input = wait.until(
    EC.element_to_be_clickable((By.XPATH, "(//input[@placeholder])[2]"))
)
to_input.click()
to_input.send_keys(Keys.CONTROL + "a", Keys.DELETE)
to_input.send_keys("Astana")
time.sleep(2)
to_input.send_keys(Keys.ENTER)

# 4. Search
search_button = wait.until(
    EC.element_to_be_clickable((By.XPATH, "//button"))
)
search_button.click()

# 5. Wait until prices appear
wait.until(
    EC.presence_of_element_located(
        (By.XPATH, "//div[contains(text(),'₸')]")
    )
)

print("Search results loaded")

# 6. Click cheapest ticket via JS
cheapest_card = wait.until(
    EC.presence_of_element_located(
        (By.XPATH, "(//div[contains(text(),'₸')])[1]")
    )
)
driver.execute_script("arguments[0].click();", cheapest_card)
print("Clicked cheapest ticket")

# 7. Wait for new tab
wait.until(lambda d: len(d.window_handles) > 1)

# 8. Switch to booking tab
driver.switch_to.window(driver.window_handles[1])
print("Switched to booking tab")

# 9. Wait for partner page to load
time.sleep(8)

# 10. CLICK BUY / CONTINUE BUTTON (universal)
buy_button = wait.until(
    EC.presence_of_element_located(
        (
            By.XPATH,
            "//button[contains(text(),'Купить') or "
            "contains(text(),'Buy') or "
            "contains(text(),'Continue') or "
            "contains(text(),'Book')]"
        )
    )
)

driver.execute_script("arguments[0].click();", buy_button)
print("Clicked BUY / CONTINUE button")

# 11. Final checkpoint
print("Reached payment flow (CAPTCHA may appear here)")

time.sleep(5)
driver.quit()
print("TEST FINISHED")
