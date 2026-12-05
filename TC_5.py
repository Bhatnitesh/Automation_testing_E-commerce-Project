from selenium import webdriver
from selenium.webdriver.common.by import By
import time
browser = webdriver.Chrome()
browser.get("https://www.saucedemo.com/")
username = "mmvr"
password = "rrvfr"
username_field = browser.find_element(By.XPATH,"//input[@id='user-name']")
password_field = browser.find_element(By.XPATH,"//input[@id='password']")
username_field.send_keys(username)
password_field.send_keys(password)
login_button = browser.find_element(By.XPATH,"//input[@id='login-button']")
login_button.click()
error = browser.find_element(By.CLASS_NAME,"error-button")
print(error.text)
time.sleep(2)
title = browser.find_element(By.CSS_SELECTOR,".title")
assert "Products" in title.text
print(title.text)
error = browser.find_element(By.CLASS_NAME,"error-button")
print(error.text)