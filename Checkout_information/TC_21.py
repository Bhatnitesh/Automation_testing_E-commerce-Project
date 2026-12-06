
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

# Add product to cart
browser.find_element(
    By.ID, "add-to-cart-sauce-labs-backpack"
).click()

# Open cart
browser.find_element(By.CLASS_NAME, "shopping_cart_link").click()

# Click Checkout
browser.find_element(By.ID, "checkout").click()

# Enter first name and last name
browser.find_element(By.ID, "first-name").send_keys("Nitesh")
browser.find_element(By.ID, "last-name").send_keys("Kumar")

# Leave postal code empty

# Click Continue
browser.find_element(By.ID, "continue").click()

# Capture validation error
error_message = wait.until(
    EC.visibility_of_element_located(
        (By.CSS_SELECTOR, "[data-test='error']")
    )
)

# Verify error message
assert error_message.text == "Error: Postal Code is required"

print("Validation Error:", error_message.text)
print("TC_021 PASSED: Postal code validation error displayed")

# Close browser
browser.quit()
