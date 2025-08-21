import time

from selenium import webdriver
from selenium.webdriver.common.by import By
driver=webdriver.Chrome()

driver.get('https://rahulshettyacademy.com/dropdownsPractise/')
driver.find_element(By.ID,'autosuggest').send_keys('ind')
time.sleep(4)
countries=driver.find_elements(By.XPATH,"//li[@class='ui-menu-item']/a")
print(len(countries))

for i in countries:
    if i.text=='India':
        i.click()
        break

#print(driver.find_element(By.ID,'autosuggest').text)

assert driver.find_element(By.ID,'autosuggest').get_attribute('value')=='India'
