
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

# Click product name
product_name_link = wait.until(
    EC.element_to_be_clickable((By.ID, "item_4_title_link"))
)

product_name = product_name_link.text
product_name_link.click()

# Wait for product details page
details_page = wait.until(
    EC.visibility_of_element_located(
        (By.CLASS_NAME, "inventory_details_name")
    )
)

# Verify product details page
assert details_page.text == product_name

print("Product Name:", details_page.text)
print("Product details page opened successfully")
print("TC_012 PASSED")

# Close browser
browser.quit()
