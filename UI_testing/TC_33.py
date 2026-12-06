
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

# Verify username field
username = wait.until(
    EC.visibility_of_element_located((By.ID, "user-name"))
)

# Verify password field
password = browser.find_element(By.ID, "password")

# Verify login button
login_button = browser.find_element(By.ID, "login-button")

# Check visibility of all elements
assert username.is_displayed()
assert password.is_displayed()
assert login_button.is_displayed()

print("Username Field: Visible")
print("Password Field: Visible")
print("Login Button: Visible")

print("TC_033 PASSED: All login page elements are visible")

# Close browser
browser.quit()
