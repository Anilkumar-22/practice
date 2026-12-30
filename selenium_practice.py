import time

from selenium import webdriver    # This will help you create session
from selenium.webdriver.chrome.service import Service    # This will help you create session
from webdriver_manager.chrome import ChromeDriverManager     # This will help you create session
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
# Fourth commit

driver = webdriver.Chrome(service= Service(ChromeDriverManager().install()))
driver.implicitly_wait(30)
driver.get("https://practicetestautomation.com/practice-test-exceptions/")
driver.find_element(By.XPATH, '//button[@id="add_btn"]') .click()
element = driver.find_element(By.XPATH,'//div[@id="row2"]/input')
print(element.is_displayed())
element.send_keys("Hello")
driver.find_element(By.XPATH, '(//button[@id="save_btn"])[2]') .click()
textt = driver.find_element(By.XPATH, '//div[@id = "confirmation"]').text
if textt == "Row 2 was saved":
    print("Saved")
driver.find_element(By.XPATH, "//button[@id = 'remove_btn']").click()
textt = driver.find_element(By.XPATH, "//div[@id = 'confirmation']").text
if textt == "Row 2 was removed":
    print("Removed")
driver.find_element(By.XPATH, '(//button[@id="edit_btn"])') .click()
driver.find_element(By.XPATH, '//div[@id="row1"]/input').clear()

driver.find_element(By.XPATH, '//button[@id="add_btn"]') .click()
driver.find_element(By.XPATH, '(//button[@id="edit_btn"])[2]') .click()
element = WebDriverWait(driver,30).until(ec.element_to_be_clickable((By.XPATH,'//div[@id="row2"]/input')))
element.send_keys("Hello")
driver.find_element(By.XPATH, '(//button[@id="save_btn"])[2]') .click()

textt = driver.find_element(By.XPATH, '//div[@id = "confirmation"]').text
if textt == "Row 2 was saved":
    print("Saved")

print(driver.find_element(By.XPATH, '//button[@id = "add_btn"]').is_displayed())
print(driver.find_element(By.XPATH, '//button[@id = "add_btn"]').is_enabled())
print(driver.find_element(By.XPATH, '//button[@id = "add_btn"]').is_selected())

print(driver.find_element(By.XPATH,'//button[@id = "add_btn"]').get_attribute("name"))

driver.close()