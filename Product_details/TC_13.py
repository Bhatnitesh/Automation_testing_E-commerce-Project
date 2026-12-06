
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

# Wait for product page
wait.until(
    EC.visibility_of_element_located((By.CLASS_NAME, "inventory_list"))
)

# Click Sauce Labs Backpack
product_link = wait.until(
    EC.element_to_be_clickable((By.ID, "item_4_title_link"))
)

product_link.click()

# Get product name
product_name = wait.until(
    EC.visibility_of_element_located(
        (By.CLASS_NAME, "inventory_details_name")
    )
).text

# Get product description
product_description = browser.find_element(
    By.CLASS_NAME, "inventory_details_desc"
).text

# Get product price
product_price = browser.find_element(
    By.CLASS_NAME, "inventory_details_price"
).text

# Expected product information
expected_name = "Sauce Labs Backpack"
expected_price = "$29.99"

# Verify product information
assert product_name == expected_name
assert product_price == expected_price
assert len(product_description) > 0

print("Product Name:", product_name)
print("Product Description:", product_description)
print("Product Price:", product_price)

print("TC_013 PASSED: Correct product details and price displayed")

# Close browser
browser.quit()
