import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()

driver.get('https://rahulshettyacademy.com/angularpractice/')

#locators: id, xpath, classname,linktext
driver.maximize_window()
driver.find_element(By.NAME,'name').send_keys("hey")
driver.find_element(By.NAME,"email").send_keys("hey@gmail.com")
driver.find_element(By.ID,'exampleInputPassword1').send_keys('T3sting@1234')
driver.find_element(By.ID,'exampleCheck1').click()
#static dropdown


#creation of xpath //tagname[@attribute='value]
#input[@type='submit']
driver.find_element(By.XPATH,'//input[@type="submit"]').click()
message=driver.find_element(By.CLASS_NAME,'alert-success').text
print(message)
assert('success' in message)

#to create a CSS selector CSS- tagname[attribute='value']
#input[type='submit']
#if u have multiple css give index to identify

time.sleep(4)
