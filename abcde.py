from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
# I am working in this module
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome(service = Service(ChromeDriverManager().install()))
driver.get("https://practicetestautomation.com/practice-test-login/")
username = driver.find_element(By.XPATH, '//li[contains(.,"Username: ")]/b[1]').text
password = driver.find_element(By.XPATH, '//li[contains(.,"Password: ")]/b[2]').text

driver.find_element(By.XPATH, '//input[@id = "username"]').send_keys(username)
driver.find_element(By.XPATH, '//input[@id = "password"]').send_keys(password)

driver.find_element(By.XPATH, '//button[@id = "submit" and @class = "btn"]').click()
# I am changing other line should rebase work
if "logged-in-successfully" in driver.current_url:
    print("Logged in successfully")
# I am changing other should rebase work
print(driver.find_element(By.XPATH, '//a[text() = "Log out"]').get_attribute("class"))
print(driver.find_element(By.XPATH, '//a[text() = "Log out"]').tag_name)
driver.close()
