
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Open browser
browser = webdriver.Chrome()
browser.maximize_window()

# Open website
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

# Add first product
product_1 = wait.until(
    EC.element_to_be_clickable(
        (By.ID, "add-to-cart-sauce-labs-backpack")
    )
)
product_1.click()

# Add second product
product_2 = browser.find_element(
    By.ID, "add-to-cart-sauce-labs-bike-light"
)
product_2.click()

# Add third product
product_3 = browser.find_element(
    By.ID, "add-to-cart-sauce-labs-bolt-t-shirt"
)
product_3.click()

# Open shopping cart
browser.find_element(By.CLASS_NAME, "shopping_cart_link").click()

# Get all cart product names
cart_products = wait.until(
    EC.visibility_of_all_elements_located(
        (By.CLASS_NAME, "inventory_item_name")
    )
)

actual_products = [product.text for product in cart_products]

# Expected products
expected_products = [
    "Sauce Labs Backpack",
    "Sauce Labs Bike Light",
    "Sauce Labs Bolt T-Shirt"
]

# Verify products
assert actual_products == expected_products

# Verify cart quantity
cart_badge = browser.find_element(
    By.CLASS_NAME, "shopping_cart_badge"
)

assert cart_badge.text == "3"

print("Products added successfully:")

for product in actual_products:
    print(product)

print("Total Products in Cart:", cart_badge.text)
print("TC_017 PASSED: All selected products appear in cart")

# Close browser
browser.quit()
