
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

# Wait for products
wait.until(
    EC.visibility_of_element_located((By.CLASS_NAME, "inventory_list"))
)

# Add Sauce Labs Backpack to cart
add_button = wait.until(
    EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-backpack"))
)
add_button.click()

# Open shopping cart
browser.find_element(By.CLASS_NAME, "shopping_cart_link").click()

# Get cart product name
cart_product = wait.until(
    EC.visibility_of_element_located((By.CLASS_NAME, "inventory_item_name"))
)

# Verify product
assert cart_product.text == "Sauce Labs Backpack"

print("Product in Cart:", cart_product.text)
print("TC_015 PASSED: Correct product appears in cart")

# Close browser
browser.quit()
