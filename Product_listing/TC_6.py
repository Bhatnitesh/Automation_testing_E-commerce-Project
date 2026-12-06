
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Open browser
browser = webdriver.Chrome()
browser.maximize_window()

# Open SauceDemo
browser.get("https://www.saucedemo.com/")

time.sleep(2)

# Login credentials
username = "standard_user"
password = "secret_sauce"

# Enter username and password
username_field = browser.find_element(By.XPATH, "//input[@id='user-name']")
password_field = browser.find_element(By.XPATH, "//input[@id='password']")

username_field.send_keys(username)
password_field.send_keys(password)

# Click login button
login_button = browser.find_element(By.XPATH, "//input[@id='login-button']")
login_button.click()

# Create explicit wait
wait = WebDriverWait(browser, 10)

# First product: Sauce Labs Backpack
Product_title_link_1 = wait.until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "#item_4_title_link"))
)

product_name_1 = Product_title_link_1.text
Product_title_link_1.click()

# Click Back to Products
back_to_product_button = wait.until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "#back-to-products"))
)
back_to_product_button.click()

# Second product: Sauce Labs Bike Light
Product_title_link_2 = wait.until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "#item_0_title_link"))
)

product_name_2 = Product_title_link_2.text
Product_title_link_2.click()

# Click Back to Products
back_to_product_button = wait.until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "#back-to-products"))
)
back_to_product_button.click()

# Verify product names
assert "Sauce Labs Backpack" in product_name_1
assert "Sauce Labs Bike Light" in product_name_2

print("TC Passed: Successfully opened both product details pages")
print("Product 1:", product_name_1)
print("Product 2:", product_name_2)

# Close browser
browser.quit()
