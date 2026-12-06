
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

# Checkout
browser.find_element(By.ID, "checkout").click()

# Enter information
browser.find_element(By.ID, "first-name").send_keys("Nitesh")
browser.find_element(By.ID, "last-name").send_keys("Kumar")
browser.find_element(By.ID, "postal-code").send_keys("110059")

# Continue
browser.find_element(By.ID, "continue").click()

# Get item total
item_total = wait.until(
    EC.visibility_of_element_located(
        (By.CLASS_NAME, "summary_subtotal_label")
    )
).text

# Expected subtotal
expected_total = "Item total: $29.99"

# Verify subtotal
assert item_total == expected_total

print("Actual Subtotal:", item_total)
print("TC_023 PASSED: Correct item subtotal displayed")

# Close browser
browser.quit()
