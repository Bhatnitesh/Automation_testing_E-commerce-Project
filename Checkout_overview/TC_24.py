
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

# Enter checkout information
browser.find_element(By.ID, "first-name").send_keys("Nitesh")
browser.find_element(By.ID, "last-name").send_keys("Kumar")
browser.find_element(By.ID, "postal-code").send_keys("110059")

# Click Continue
browser.find_element(By.ID, "continue").click()

# Get item subtotal
item_total = wait.until(
    EC.visibility_of_element_located(
        (By.CLASS_NAME, "summary_subtotal_label")
    )
).text

# Get tax amount
tax_amount = browser.find_element(
    By.CLASS_NAME, "summary_tax_label"
).text

# Get final total
final_total = browser.find_element(
    By.CLASS_NAME, "summary_total_label"
).text

# Expected values
expected_tax = "Tax: $2.40"
expected_total = "Total: $32.39"

# Verify tax and final total
assert tax_amount == expected_tax
assert final_total == expected_total

print("Item Subtotal:", item_total)
print("Tax Amount:", tax_amount)
print("Final Total:", final_total)

print("TC_024 PASSED: Correct tax and final total displayed")

# Close browser
browser.quit()
