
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
username_field = browser.find_element(By.ID, "user-name")
password_field = browser.find_element(By.ID, "password")

username_field.send_keys(username)
password_field.send_keys(password)

# Click login button
login_button = browser.find_element(By.ID, "login-button")
login_button.click()

# First product: Sauce Labs Backpack
Product_title_link_1 = wait.until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "#item_4_title_link"))
)

Product_title_link_1.click()

# Get first product name and price
product_name_1 = wait.until(
    EC.visibility_of_element_located((By.CLASS_NAME, "inventory_details_name"))
).text

product_price_1 = browser.find_element(
    By.CLASS_NAME, "inventory_details_price"
).text

# Verify first product
assert product_name_1 == "Sauce Labs Backpack"
assert product_price_1 == "$29.99"

print("Product 1 Name:", product_name_1)
print("Product 1 Price:", product_price_1)
print("Product 1 Test Passed")

# Back to Products
back_button = browser.find_element(By.ID, "back-to-products")
back_button.click()

# Second product: Sauce Labs Bike Light
Product_title_link_2 = wait.until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "#item_0_title_link"))
)

Product_title_link_2.click()

# Get second product name and price
product_name_2 = wait.until(
    EC.visibility_of_element_located((By.CLASS_NAME, "inventory_details_name"))
).text

product_price_2 = browser.find_element(
    By.CLASS_NAME, "inventory_details_price"
).text

# Verify second product
assert product_name_2 == "Sauce Labs Bike Light"
assert product_price_2 == "$9.99"

print("Product 2 Name:", product_name_2)
print("Product 2 Price:", product_price_2)
print("Product 2 Test Passed")

# Final result
print("TC_007 PASSED: Product names and prices are correct")

# Close browser
browser.quit()
