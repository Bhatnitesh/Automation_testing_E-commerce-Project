
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Open browser
browser = webdriver.Chrome()
browser.maximize_window()

# Open SauceDemo website
browser.get("https://www.saucedemo.com/")

wait = WebDriverWait(browser, 10)

# Locate password field
password = wait.until(
    EC.visibility_of_element_located((By.ID, "password"))
)

# Enter password
password.send_keys("secret_sauce")

# Get password field type
password_type = password.get_attribute("type")

# Verify password masking
assert password_type == "password"

print("Password Field Type:", password_type)
print("TC_036 PASSED: Password is hidden")

# Close browser
browser.quit()
