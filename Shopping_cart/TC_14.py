
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Open browser
browser = webdriver.Chrome()
browser.maximize_window()

# Open SauceDemo
browser.get("https://www.saucedemo.com/")

wait = WebDriverWait(browser, 10)

# Login credentials
username = "standard_user"
password = "secret_sauce"

# Enter username and password
browser.find_element(By.ID, "user-name").send_keys(username)
browser.find_element(By.ID, "password").send_keys(password)

# Click login
browser.find_element(By.ID, "login-button").click()

# Wait for products page
wait.until(
    EC.visibility_of_element_located((By.CLASS_NAME, "inventory_list"))
)

# Click shopping cart
cart_icon = wait.until(
    EC.element_to_be_clickable((By.CLASS_NAME, "shopping_cart_link"))
)
cart_icon.click()

# Verify cart page
cart_title = wait.until(
    EC.visibility_of_element_located((By.CLASS_NAME, "title"))
)

assert cart_title.text == "Your Cart"

print("Cart Page Title:", cart_title.text)
print("TC_014 PASSED: Shopping cart opened successfully")

# Close browser
browser.quit()
