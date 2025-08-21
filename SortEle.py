from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get('https://rahulshettyacademy.com/seleniumPractise/#/offers')
sortedList=[]
driver.find_element(By.XPATH,'//tr/th/span').click()
l=driver.find_elements(By.XPATH,'//tr/td[1]')
for i in l:
    sortedList.append(i.text)
print(sortedList)

orglist=sortedList.copy()
sortedList.sort()
print(orglist)
print(sortedList)
assert orglist==sortedList