import time

from selenium import webdriver
from selenium.webdriver.common.by import By
driver=webdriver.Chrome()
name='Arc'
driver.get('https://rahulshettyacademy.com/AutomationPractice/')
driver.find_element(By.XPATH,"//input[@class='inputs']").send_keys(name)
driver.find_element(By.ID,'alertbtn').click()
alert=driver.switch_to.alert
txt = alert.text
assert name in txt
time.sleep(2)
alert.accept()
time.sleep(2)
assert name in txt