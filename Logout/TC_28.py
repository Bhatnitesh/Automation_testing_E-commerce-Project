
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

# First Login
browser.find_element(By.ID, "user-name").send_keys("standard_user")
browser.find_element(By.ID, "password").send_keys("secret_sauce")
browser.find_element(By.ID, "login-button").click()

# Wait for products page
wait.until(
    EC.visibility_of_element_located((By.CLASS_NAME, "inventory_list"))
)

print("First Login Successful")

# Open menu
browser.find_element(By.ID, "react-burger-menu-btn").click()

# Click Logout
logout_button = wait.until(
    EC.element_to_be_clickable((By.ID, "logout_sidebar_link"))
)
logout_button.click()

# Wait for login page
wait.until(
    EC.visibility_of_element_located((By.ID, "login-button"))
)

print("Logout Successful")

# Login again
browser.find_element(By.ID, "user-name").send_keys("standard_user")
browser.find_element(By.ID, "password").send_keys("secret_sauce")
browser.find_element(By.ID, "login-button").click()

# Verify second login
inventory_page = wait.until(
    EC.visibility_of_element_located((By.CLASS_NAME, "inventory_list"))
)

assert inventory_page.is_displayed()

print("Second Login Successful")
print("TC_028 PASSED: User successfully logged in again")

# Close browser
browser.quit()
