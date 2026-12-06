
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Open browser
browser = webdriver.Chrome()
browser.maximize_window()

# Open inventory URL directly without login
browser.get("https://www.saucedemo.com/inventory.html")

wait = WebDriverWait(browser, 10)

# Wait for login page to appear
login_button = wait.until(
    EC.visibility_of_element_located((By.ID, "login-button"))
)

# Verify redirection to login page
assert login_button.is_displayed()
assert browser.current_url == "https://www.saucedemo.com/"

print("Current URL:", browser.current_url)
print("Login Button: Visible")
print("TC_035 PASSED: User redirected to login page")

# Close browser
browser.quit()
