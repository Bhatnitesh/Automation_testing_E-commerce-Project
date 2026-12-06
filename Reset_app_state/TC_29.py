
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

# Verify cart badge
cart_badge = wait.until(
    EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge"))
)

assert cart_badge.text == "1"
print("Cart Count Before Reset:", cart_badge.text)

# Open menu
browser.find_element(By.ID, "react-burger-menu-btn").click()

# Click Reset App State
reset_button = wait.until(
    EC.element_to_be_clickable((By.ID, "reset_sidebar_link"))
)
reset_button.click()

# Verify cart badge is cleared
wait.until(
    EC.invisibility_of_element_located(
        (By.CLASS_NAME, "shopping_cart_badge")
    )
)

cart_badges = browser.find_elements(By.CLASS_NAME, "shopping_cart_badge")

assert len(cart_badges) == 0

print("Cart Count After Reset: 0")
print("TC_029 PASSED: Cart cleared after resetting app state")

# Close browser
browser.quit()
