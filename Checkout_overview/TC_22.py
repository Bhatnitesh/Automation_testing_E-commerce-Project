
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

# Add product to cart
browser.find_element(
    By.ID, "add-to-cart-sauce-labs-backpack"
).click()

# Open cart
browser.find_element(By.CLASS_NAME, "shopping_cart_link").click()

# Click Checkout
browser.find_element(By.ID, "checkout").click()

# Enter checkout information
browser.find_element(By.ID, "first-name").send_keys("Nitesh")
browser.find_element(By.ID, "last-name").send_keys("Kumar")
browser.find_element(By.ID, "postal-code").send_keys("110059")

# Click Continue
browser.find_element(By.ID, "continue").click()

# Verify overview page
overview_title = wait.until(
    EC.visibility_of_element_located((By.CLASS_NAME, "title"))
)

assert overview_title.text == "Checkout: Overview"

# Verify product name
product_name = browser.find_element(
    By.CLASS_NAME, "inventory_item_name"
).text

assert product_name == "Sauce Labs Backpack"

# Verify product price
product_price = browser.find_element(
    By.CLASS_NAME, "inventory_item_price"
).text

assert product_price == "$29.99"

print("Overview Page:", overview_title.text)
print("Product Name:", product_name)
print("Product Price:", product_price)
print("TC_022 PASSED: Checkout overview displayed correctly")

# Close browser
browser.quit()
