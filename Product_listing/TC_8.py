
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

# Select product
product = wait.until(
    EC.element_to_be_clickable((By.ID, "item_4_title_link"))
)
product.click()

# Get product name
product_name = wait.until(
    EC.visibility_of_element_located(
        (By.CLASS_NAME, "inventory_details_name")
    )
).text

# Click Add to Cart button
add_to_cart_button = wait.until(
    EC.element_to_be_clickable((By.ID, "add-to-cart"))
)
add_to_cart_button.click()

# Verify button changes to Remove
remove_button = wait.until(
    EC.visibility_of_element_located((By.ID, "remove"))
)

# Verify cart badge
cart_badge = browser.find_element(By.CLASS_NAME, "shopping_cart_badge")

assert cart_badge.text == "1"

print("Product Name:", product_name)
print("Product added successfully to cart")
print("Cart Quantity:", cart_badge.text)
print("TC_008 PASSED")

# Close browser
browser.quit()
