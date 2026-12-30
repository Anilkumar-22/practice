"""Select:  we have total three types of select methods we should pass the dropdown element

                          Select(dropdown_element).select_by_visible_text()
                          Select(dropdown_element).select_by_value()
                          Select(dropdown_element).select_by_index()
   deselect:
                          Select(dropdown_element).deselect_all()
                          Select(dropdown_element).deselect_by_visible_text()
                          Select(dropdown_element).deselect_by_value()
                          Select(dropdown_element).deselect_by_index()
   retrive
                          Select(dropdown_element).options      # Will give list of all options available
                          Select(dropdown_element).is_multiple  # Check whether the select is multiselect or single select dropdown
                          Select(dropdown_element).first_selected_option
                          Select(dropdown_element).all_selected_options


"""



import time
# I am working in this module

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

driver = webdriver.Chrome(service = Service(ChromeDriverManager().install()))
driver.implicitly_wait(60)
# driver.get("https://practice.expandtesting.com/dropdown")
#
# dropdown = driver.find_element(By.XPATH, '//select[@id = "country"]')
# for option in Select(dropdown).options:
#     print(option.text)
# Select(dropdown).select_by_value("AL")
# time.sleep(5)
# driver.quit()

driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/recruitment/viewCandidates")
driver.find_element(By.XPATH, '//div/label[text() = "Job Title"]/../..//div[text() = "-- Select --"]').click()
driver.find_element(By.XPATH, '//span[text() = "Chief Executive Officer"]').click()

time.sleep(5)
driver.quit()