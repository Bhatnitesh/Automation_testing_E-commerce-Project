
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Open browser
browser = webdriver.Chrome()
browser.maximize_window()

# Open SauceDemo website
browser.get("https://www.saucedemo.com/")

# Set a longer wait because this user may experience delays
wait = WebDriverWait(browser, 30)

# Enter performance_glitch_user credentials
browser.find_element(By.ID, "user-name").send_keys("performance_glitch_user")
browser.find_element(By.ID, "password").send_keys("secret_sauce")

# Click Login
browser.find_element(By.ID, "login-button").click()

# Wait until products page appears
products_page = wait.until(
    EC.visibility_of_element_located((By.CLASS_NAME, "inventory_list"))
)

# Verify successful login
assert products_page.is_displayed()

# Get page title
page_title = browser.find_element(By.CLASS_NAME, "title").text

assert page_title == "Products"

print("Login Username: performance_glitch_user")
print("Page Title:", page_title)
print("TC_040 PASSED: User logged in successfully")

# Close browser
browser.quit()
