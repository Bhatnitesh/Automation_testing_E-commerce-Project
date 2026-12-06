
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

# Login
browser.find_element(By.ID, "user-name").send_keys("standard_user")
browser.find_element(By.ID, "password").send_keys("secret_sauce")
browser.find_element(By.ID, "login-button").click()

# Wait for products page
wait.until(
    EC.visibility_of_element_located((By.CLASS_NAME, "inventory_list"))
)

# Open menu
browser.find_element(By.ID, "react-burger-menu-btn").click()

# Wait for Logout button
logout_button = wait.until(
    EC.element_to_be_clickable((By.ID, "logout_sidebar_link"))
)

# Click Logout
logout_button.click()

# Verify login page appears
login_button = wait.until(
    EC.visibility_of_element_located((By.ID, "login-button"))
)

assert login_button.is_displayed()

print("Login Page URL:", browser.current_url)
print("TC_027 PASSED: User successfully logged out")

# Close browser
browser.quit()
