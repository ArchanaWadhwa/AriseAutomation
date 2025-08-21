from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from PageObjects.BasicDetailsPage import BasicDetailsPage
from Utils.UtilDemo import BrowserUtil

class CreateAccountPage(BrowserUtil):

    def __init__(self,driver):
        super().__init__(driver)
        self.driver=driver
        self.CreateAccMsg=(By.XPATH, '//*[@id="grid"]/div/div[5]/div/div/div[1]/h2')
        self.AgreementMsg=(By.CLASS_NAME, 'PIIAgreement-div')
        self.CreateButtonMsg=(By.ID, 'btnCreateAccountNext')
        self.country_check=(By.ID, 'CountryId')
        self.agreement1=(By.CLASS_NAME, 'TextMessageConsent-div')
        self.agreement2=(By.CLASS_NAME, 'Above18Agreement-div')
        self.agreement3=(By.CLASS_NAME, 'SignedNda-div')
        self.agreement4=(By.CLASS_NAME, 'NotEmploymentAgreement-div')
        self.agreement5=(By.CLASS_NAME, 'PIIAgreement-div')
        self.createAccButton=(By.ID, 'btnCreateAccountNext')

    def createAcc(self,country_name):
        # wait=WebDriverWait(self.driver,20)
        createAccMsg=self.waitUtil(self.CreateAccMsg).text
       # createAccMsg = wait.until(expected_conditions.visibility_of_element_located((self.CreateAccMsg))).text
        print(createAccMsg)
        assert 'before you get started' in createAccMsg
        country = self.driver.find_element(*self.country_check).text
        country1 = country.strip()
        print(country1)
        assert country1 == country_name
        self.waitUtil(self.AgreementMsg)
        #wait.until(expected_conditions.visibility_of_element_located(self.AgreementMsg))
        # Select CheckBox
        self.driver.find_element(*self.agreement1).click()
        self.driver.find_element(*self.agreement2).click()
        self.driver.execute_script('window.scrollBy(0,700)')
        self.driver.find_element(*self.agreement3).click()
        self.driver.find_element(*self.agreement4).click()
        self.driver.find_element(*self.agreement5).click()
        # Scroll
        self.driver.execute_script('window.scrollBy(0,700)')
        self.waitUtil(self.CreateButtonMsg)
        # wait.until(expected_conditions.visibility_of_element_located(self.CreateButtonMsg))
        # click on create account
        self.driver.find_element(*self.createAccButton).click()


