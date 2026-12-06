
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

# Select Name (A to Z) sorting option
sort_dropdown = wait.until(
    EC.element_to_be_clickable((By.CLASS_NAME, "product_sort_container"))
)

sort_dropdown.click()

from selenium.webdriver.support.ui import Select

sort_option = Select(sort_dropdown)
sort_option.select_by_value("az")

# Get all product names
product_elements = wait.until(
    EC.visibility_of_all_elements_located(
        (By.CLASS_NAME, "inventory_item_name")
    )
)

actual_product_names = [product.text for product in product_elements]

# Create expected alphabetical order
expected_product_names = sorted(actual_product_names)

# Verify sorting
assert actual_product_names == expected_product_names

print("Products displayed in A to Z order:")

for product in actual_product_names:
    print(product)

print("TC_009 PASSED: Products are sorted alphabetically A to Z")

# Close browser
browser.quit()
