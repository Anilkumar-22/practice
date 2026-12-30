"""Windows: you have two types one new tab and new window both works in same way
the selenium can store those current_window_handle string and swtich to that
                   driver.switch_to.window(current_window_handle)
                   window_handlers = window_handles  # Gives the list of windows opened
                   driver.switch_to.new_window()  # Gives the new empty tab and switches to that tab
   Alerts: You have three types alert.accept() alert.dismiss() alert.send_key() and then accept()
                   driver.switch_to.alert.accept()
                   driver.switch_to.alert.dismiss()
                   driver.switch_to.alert.send_key()
   frames: You can see any frames from out side DOM but when you want to work on any element you have to switch to that frame from frame one to deeper frame
   if you want to move out of all nested frames you can use defalut_context
                   driver.switch_to.frame()
                   driver.switch_to.defalut_content()
                   driver.switch_to.parent_frame()
"""


#Fifth commit

# I will create conflict when pushing and wont allow push

import time
# I am also updating same file to create conflict in push
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By

driver = webdriver.Chrome(service = Service(ChromeDriverManager().install()))
driver.get("https://demo.automationtesting.in/Windows.html")
main_window = driver.current_window_handle
driver.switch_to.new_window()                     # This will create new tab in same browser session for this
driver.get("https://www.selenium.dev/")
print(driver.current_window_handle)
driver.switch_to.new_window()
driver.get("https://www.google.com/")
print(driver.current_window_handle)
window_handler = driver.window_handles            # This is list
driver.switch_to.window(main_window)
time.sleep(5)

driver.quit()


driver = webdriver.Chrome(service = Service(ChromeDriverManager().install()))
driver.implicitly_wait(30)
driver.get("https://demo.automationtesting.in/Windows.html")
driver.find_element(By.XPATH, '//a[contains(text(),"Open New Seperate Windows")]').click()
main_window_handle = driver.current_window_handle
driver.find_element(By.XPATH, '//button[contains(text(),"click") and @onclick = "newwindow()"]').click()
driver.switch_to.window(main_window_handle)
driver.find_element(By.XPATH, '//button[contains(text(),"click") and @onclick = "newwindow()"]').click()
driver.switch_to.window(main_window_handle)
time.sleep(5)
driver.quit()


driver = webdriver.Chrome(service = Service(ChromeDriverManager().install()))
driver.implicitly_wait(30)
driver.get("https://demo.automationtesting.in/Alerts.html")
driver.find_element(By.XPATH, '//button[contains(text(), "click the button")]').click()
time.sleep(5)
driver.switch_to.alert.accept()

driver.find_element(By.XPATH, '//a[contains(text(), "Alert with OK & Cancel")]').click()
driver.find_element(By.XPATH, '//button[contains(text(), "click the button")]').click()
time.sleep(5)
print(driver.switch_to.alert.text)
driver.switch_to.alert.dismiss()
time.sleep(5)

driver.find_element(By.XPATH, '//a[contains(text(), "Alert with Textbox")]').click()
driver.find_element(By.XPATH, '//button[contains(text(), "click the button")]').click()
time.sleep(5)
print(driver.switch_to.alert.text)
driver.switch_to.alert.send_keys("Anil")
driver.switch_to.alert.accept()
time.sleep(5)

driver.close()


driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.implicitly_wait(30)
driver.get("https://demo.automationtesting.in/Frames.html")
driver.switch_to.frame(driver.find_element(By.XPATH,'//iframe[@id = "singleframe"]'))
driver.find_element(By.XPATH, '//input[@type = "text"]').send_keys("Hello")
try :
    print("first")
    driver.find_element(By.XPATH, '//a[contains(text(),"Iframe with in an Iframe")]').click()
    print("all")
except:
    driver.switch_to.default_content()
    print("except")
    driver.find_element(By.XPATH, '//a[contains(text(),"Iframe with in an Iframe")]').click()
    print("except")
finally:
    time.sleep(5)
    driver.close()


driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.implicitly_wait(30)
driver.get("https://demo.automationtesting.in/Frames.html")

driver.find_element(By.XPATH, '//a[contains(text(),"Iframe with in an Iframe")]').click()
driver.switch_to.frame(driver.find_element(By.XPATH, '//iframe[@src = "SingleFrame.html"]'))
print(driver.find_element(By.XPATH, '//h5').text)
driver.find_element(By.XPATH, '//input[@type = "text"]').send_keys("Hello")
print(driver.find_element(By.XPATH, '//input[@type = "text"]').get_attribute("value"))      # You can see the DOM of all frames but when you want to work on that frame you have to go deeper and deeper to work on that particular frame elements or objects
time.sleep(5)
driver.switch_to.default_content()
print(driver.find_element(By.XPATH, '//a[contains(text(),"Iframe with in an Iframe")]').text)
time.sleep(5)

driver.close()
