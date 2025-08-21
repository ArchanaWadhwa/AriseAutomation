import time

from selenium import webdriver
#chrome driver service -> first talk to chrome driver, this driver is a middle man and this driver will trigger commands on chrome broweser

driver=webdriver.Chrome()
driver.get("https://rahulshettyacademy.com")
time.sleep(2)

#import chrome browser manually
#download chrome driver for windows
#extract and put the path in
# creating an object for the Service where path is stored ->Service_obj=Service=("give path of chrome driver")
#invoking the chrome driver using this driver=webdriver.chrome(Service=Service_obj)


#maximze the window
driver.maximize_window()

#title of the tab
print(driver.title)
print(driver.current_url) #get current url

#if u want to run on firefox ->
#driver=webdriver.Firefox()


