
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

# Login
browser.find_element(By.ID, "user-name").send_keys("standard_user")
browser.find_element(By.ID, "password").send_keys("secret_sauce")
browser.find_element(By.ID, "login-button").click()

# Wait for products page
wait.until(
    EC.visibility_of_element_located((By.CLASS_NAME, "inventory_list"))
)

# Add multiple products to cart
browser.find_element(
    By.ID, "add-to-cart-sauce-labs-backpack"
).click()

browser.find_element(
    By.ID, "add-to-cart-sauce-labs-bike-light"
).click()

browser.find_element(
    By.ID, "add-to-cart-sauce-labs-bolt-t-shirt"
).click()

print("Three products added to cart")

# Open shopping cart
browser.find_element(By.CLASS_NAME, "shopping_cart_link").click()

# Verify cart product count
cart_items = browser.find_elements(By.CLASS_NAME, "cart_item")

assert len(cart_items) == 3

print("Cart Product Count:", len(cart_items))

# Click Checkout
browser.find_element(By.ID, "checkout").click()

# Enter checkout information
browser.find_element(By.ID, "first-name").send_keys("John")
browser.find_element(By.ID, "last-name").send_keys("Doe")
browser.find_element(By.ID, "postal-code").send_keys("110059")

# Continue to overview
browser.find_element(By.ID, "continue").click()

# Wait for overview page
wait.until(
    EC.visibility_of_element_located((By.ID, "finish"))
)

# Verify all selected products are displayed
overview_items = browser.find_elements(By.CLASS_NAME, "cart_item")

assert len(overview_items) == 3

print("Overview Product Count:", len(overview_items))

# Click Finish
browser.find_element(By.ID, "finish").click()

# Verify order confirmation
confirmation_message = wait.until(
    EC.visibility_of_element_located((By.CLASS_NAME, "complete-header"))
).text

expected_message = "Thank you for your order!"

assert confirmation_message == expected_message

print("Confirmation Message:", confirmation_message)
print("TC_038 PASSED: Multiple product order completed successfully")

# Close browser
browser.quit()
