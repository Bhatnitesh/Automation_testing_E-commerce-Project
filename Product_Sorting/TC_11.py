
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

# Open browser
browser = webdriver.Chrome()
browser.maximize_window()

# Open SauceDemo
browser.get("https://www.saucedemo.com/")

wait = WebDriverWait(browser, 10)

# Login credentials
username = "standard_user"
password = "secret_sauce"

# Enter username and password
username_field = browser.find_element(By.ID, "user-name")
password_field = browser.find_element(By.ID, "password")

username_field.send_keys(username)
password_field.send_keys(password)

# Click login button
login_button = browser.find_element(By.ID, "login-button")
login_button.click()

# Wait for product page
wait.until(
    EC.visibility_of_element_located((By.CLASS_NAME, "inventory_list"))
)

# Select Price (Low to High)
sort_dropdown = wait.until(
    EC.element_to_be_clickable((By.CLASS_NAME, "product_sort_container"))
)

sort_option = Select(sort_dropdown)
sort_option.select_by_value("lohi")

# Get all product prices
price_elements = wait.until(
    EC.visibility_of_all_elements_located(
        (By.CLASS_NAME, "inventory_item_price")
    )
)

actual_prices = [
    float(price.text.replace("$", ""))
    for price in price_elements
]

# Verify price sorting
expected_prices = sorted(actual_prices)

assert actual_prices == expected_prices

print("Products sorted by price (Low to High):")

for price in actual_prices:
    print("$", price)

print("TC_011 PASSED: Products are sorted from lowest to highest price")

# Close browser
browser.quit()
