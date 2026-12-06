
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

# Enter username
browser.find_element(By.ID, "user-name").send_keys("standard_user")

# Enter password
browser.find_element(By.ID, "password").send_keys("secret_sauce")

# Click Login
browser.find_element(By.ID, "login-button").click()

# Wait for product page title
product_title = wait.until(
    EC.visibility_of_element_located((By.CLASS_NAME, "title"))
)

# Verify title
assert product_title.text == "Products"

print("Page Title:", product_title.text)
print("TC_034 PASSED: Products title displayed successfully")

# Close browser
browser.quit()
