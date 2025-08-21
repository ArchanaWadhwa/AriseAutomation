import json
import time
from webbrowser import register

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from PageObjects.BasicDetailsPage import BasicDetailsPage
from PageObjects.CreateAccPage import CreateAccountPage
from PageObjects.RegisterPage import RegisterPage

test_data_path='C:\\Users\\archana.wadhwa\\PycharmProjects\\PythonProject\\Data\\test_arise.json'
with open(test_data_path) as f:
    test_data=json.load(f)
    test_list=test_data["data"]

@pytest.mark.smoke
@pytest.mark.parametrize('data_load',test_list)
def test_e2e(browserInstace,data_load):
    #calling the below from fixture
    # chrome_opt = webdriver.ChromeOptions()
    # chrome_opt.add_argument("--start-maximized")
    #
    # driver = webdriver.Chrome(options=chrome_opt)
    #
    # driver.implicitly_wait(5)

    #intialise driver to browserInstance, since we need value from the fixture
    driver=browserInstace
    # driver.get('https://bravoregister.arise.com')
    # print(driver.title)
    # wait = WebDriverWait(driver, 20)
    # wait.until(expected_conditions.visibility_of_element_located(
    #     (By.XPATH, "//h2[@class='main-head-center-2 register-center-head']")))
    # RegMsg = driver.find_element(By.XPATH, "//h2[@class='main-head-center-2 register-center-head']").text
    # assert 'Register' in RegMsg
    #
    # driver.find_element(By.ID, 'email').send_keys('auto136@gmail.com')
    # driver.find_element(By.ID, 'username-2').send_keys('auto136')
    # driver.find_element(By.ID, 'pwd').send_keys('T3sting@1234')
    # driver.find_element(By.ID, 'btnUserNext').click()

    regPage =RegisterPage(driver)
    createAccount=regPage.register(data_load["email"],data_load["username"],data_load["password"])

    # invoke it from a class

    createAccount.createAcc('India')

    # invoke Basic details page
    basicDetails = BasicDetailsPage(driver)
    basicDetails.enterBasicInfo(data_load["firstname"], data_load["lastname"], data_load["DOB"])

    # create account page
    # createAccMsg = wait.until(expected_conditions.visibility_of_element_located(
    #     (By.XPATH, '//*[@id="grid"]/div/div[5]/div/div/div[1]/h2'))).text
    # print(createAccMsg)
    # assert 'before you get started' in createAccMsg
    # country = driver.find_element(By.ID, 'CountryId').text
    # country1 = country.strip()
    # print(country1)
    # assert country1 == 'India'

    # wait.until(expected_conditions.visibility_of_element_located((By.CLASS_NAME, 'PIIAgreement-div')))
    # # Select CheckBox
    # driver.find_element(By.CLASS_NAME, 'TextMessageConsent-div').click()
    # driver.find_element(By.CLASS_NAME, 'Above18Agreement-div').click()
    # driver.execute_script('window.scrollBy(0,700)')
    # driver.find_element(By.CLASS_NAME, 'SignedNda-div').click()
    # driver.find_element(By.CLASS_NAME, 'NotEmploymentAgreement-div').click()
    # driver.find_element(By.CLASS_NAME, 'PIIAgreement-div').click()
    # # Scroll
    # driver.execute_script('window.scrollBy(0,700)')
    # wait.until(expected_conditions.visibility_of_element_located((By.ID, 'btnCreateAccountNext')))
    # # click on create account
    # driver.find_element(By.ID, 'btnCreateAccountNext').click()


    # create account page



    # success = wait.until(expected_conditions.visibility_of_element_located(
    #     (By.XPATH, '//*[@id="grid"]/div/div[4]/div/div/div[1]/h2'))).text
    # assert 'Tell us about yourself' == success
    #
    # # fill details in create account page
    # driver.find_element(By.ID, 'firstname').send_keys('auto')
    # # time.sleep(2)
    # driver.find_element(By.ID, 'lastname').send_keys('wadhax')
    # # time.sleep(2)
    # driver.find_element(By.ID, 'Date').send_keys('18/08/2007')
    # driver.find_element(By.CLASS_NAME, 'selected-input').send_keys('eng')
    # # time.sleep(2)
    # wait.until(expected_conditions.visibility_of_element_located((By.XPATH, "//ul[@class='autocomplete-list']/li")))
    # list = driver.find_elements(By.XPATH, "//ul[@class='autocomplete-list']/li")
    # print(len(list))
    # for i in list:
    #     if i.text == 'English':
    #         i.click()
    #         break
    # # Language=driver.find_element(By.ID,'selected-input').get_attribute('value')
    # # print(Language)
    # time.sleep(2)
    #
    # # click on Next
    # # driver.find_element(By.CLASS_NAME,'formBasic').click()
    # driver.find_element(By.ID, 'btnBasicSumbit').click()
    #
    # # inside Contact details page
    # ContactDetail = wait.until(expected_conditions.visibility_of_element_located((By.ID, "btnLocationSubmit")))

    # assert 'contact' in ContactDetail

