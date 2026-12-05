from selenium import webdriver
from selenium.webdriver.common.by import By
import time
browser = webdriver.Chrome()
browser.maximize_window()
browser.get("https://www.saucedemo.com/")
time.sleep(2)
username = "standard_user"
password = "secret_sauce"
username_field = browser.find_element(By.XPATH,"//input[@id='user-name']")
password_field = browser.find_element(By.XPATH,"//input[@id='password']")
username_field.send_keys(username)
password_field.send_keys(password)
login_button = browser.find_element(By.XPATH,"//input[@id='login-button']")
login_button.click()
title = browser.find_element(By.CSS_SELECTOR,".title")
assert "Products" in title.text
print(title.text)
