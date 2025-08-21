import time
from unittest import expectedFailure

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


#make it headless

# chrome_opt=webdriver.ChromeOptions()
# chrome_opt.add_argument('headless')
# driver=webdriver.Chrome(options=chrome_opt)


#with head
driver=webdriver.Chrome()

driver.implicitly_wait(5)
driver.get('https://rahulshettyacademy.com/loginpagePractise/')
driver.find_element(By.XPATH,'/html/body/a').click()
windows_opened=driver.window_handles
print(windows_opened)
driver.switch_to.window(windows_opened[1])
email=driver.find_element(By.XPATH,'//*[@id="interview-material-container"]/div/div[2]/p[2]/strong/a').text
driver.close()

driver.switch_to.window(windows_opened[0])
driver.find_element(By.ID,'username').send_keys(email)
driver.find_element(By.ID,'password').send_keys('T3sting@1234')
driver.find_element(By.ID,'signInBtn').click()
wait=WebDriverWait(driver,10)
error_msg=wait.until(expected_conditions.visibility_of_element_located((By.CLASS_NAME,'alert-danger')))
#error_msg=driver.find_element(By.CLASS_NAME,'alert alert-danger col-md-12').text
print('abc')
print(error_msg.text)