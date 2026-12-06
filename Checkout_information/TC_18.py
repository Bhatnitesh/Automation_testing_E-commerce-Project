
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

# Open shopping cart
browser.find_element(By.CLASS_NAME, "shopping_cart_link").click()

# Click Checkout
checkout_button = wait.until(
    EC.element_to_be_clickable((By.ID, "checkout"))
)
checkout_button.click()

# Verify checkout information page
checkout_title = wait.until(
    EC.visibility_of_element_located((By.CLASS_NAME, "title"))
)

assert checkout_title.text == "Checkout: Your Information"

print("Checkout Page:", checkout_title.text)
print("TC_018 PASSED: Checkout information page opened successfully")

# Close browser
browser.quit()
