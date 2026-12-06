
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

# Add product to cart
browser.find_element(
    By.ID, "add-to-cart-sauce-labs-backpack"
).click()

# Open cart
browser.find_element(By.CLASS_NAME, "shopping_cart_link").click()

# Checkout
browser.find_element(By.ID, "checkout").click()

# Enter customer information
browser.find_element(By.ID, "first-name").send_keys("John")
browser.find_element(By.ID, "last-name").send_keys("Doe")
browser.find_element(By.ID, "postal-code").send_keys("110059")

# Continue
browser.find_element(By.ID, "continue").click()

# Wait for overview page
wait.until(
    EC.visibility_of_element_located(
        (By.ID, "finish")
    )
)

# Finish order
browser.find_element(By.ID, "finish").click()

# Verify confirmation message
confirmation_message = wait.until(
    EC.visibility_of_element_located(
        (By.CLASS_NAME, "complete-header")
    )
).text

expected_message = "Thank you for your order!"

assert confirmation_message == expected_message

print("Confirmation Message:", confirmation_message)
print("TC_026 PASSED: Order confirmation message displayed")

# Close browser
browser.quit()
