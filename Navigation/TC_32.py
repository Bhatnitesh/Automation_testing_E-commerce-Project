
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

# Click cart icon
browser.find_element(
    By.CLASS_NAME, "shopping_cart_link"
).click()

# Verify cart page
cart_title = wait.until(
    EC.visibility_of_element_located((By.CLASS_NAME, "title"))
)

assert cart_title.text == "Your Cart"

# Click Continue Shopping
browser.find_element(By.ID, "continue-shopping").click()

# Verify products page opens
products_page = wait.until(
    EC.visibility_of_element_located((By.CLASS_NAME, "inventory_list"))
)

assert products_page.is_displayed()

print("Page Title:", browser.find_element(By.CLASS_NAME, "title").text)
print("TC_032 PASSED: Continue Shopping opened products page")

# Close browser
browser.quit()
