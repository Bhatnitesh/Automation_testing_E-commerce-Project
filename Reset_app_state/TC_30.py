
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

# Add backpack to cart
browser.find_element(
    By.ID, "add-to-cart-sauce-labs-backpack"
).click()

# Verify button changes to Remove
remove_button = browser.find_element(
    By.ID, "remove-sauce-labs-backpack"
)

assert remove_button.text == "Remove"
print("Button Before Reset:", remove_button.text)

# Open menu
browser.find_element(By.ID, "react-burger-menu-btn").click()

# Click Reset App State
reset_button = wait.until(
    EC.element_to_be_clickable((By.ID, "reset_sidebar_link"))
)
reset_button.click()

# Wait for menu to close and product button to return
add_button = wait.until(
    EC.visibility_of_element_located(
        (By.ID, "add-to-cart-sauce-labs-backpack")
    )
)

# Verify Add to Cart button
assert add_button.text == "Add to cart"

print("Button After Reset:", add_button.text)
print("TC_030 PASSED: Add to Cart button appeared again")

# Close browser
browser.quit()
