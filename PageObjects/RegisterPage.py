from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from PageObjects.CreateAccPage import CreateAccountPage
from Utils.UtilDemo import BrowserUtil


class RegisterPage(BrowserUtil):

    #create constructor
    def __init__(self,driver):
        super().__init__(driver)
        self.driver=driver
        self.email_input=(By.ID,'email') #we are considering this as a tuple
        self.username_input=(By.ID, 'username-2')
        self.password_input=(By.ID, 'pwd')
        self.register_button=(By.ID, 'btnUserNext')
        self.waitLoc=(By.XPATH, "//h2[@class='main-head-center-2 register-center-head']")


    def register(self,email,username,password):
        self.driver.get('https://bravoregister.arise.com')
        print(self.title_for_util())

        self.waitUtil(self.waitLoc)
        # wait = WebDriverWait(self.driver, 20)
        # wait.until(expected_conditions.visibility_of_element_located(
        #     (By.XPATH, "//h2[@class='main-head-center-2 register-center-head']")))
        RegMsg = self.driver.find_element(*self.waitLoc).text
        assert 'Register' in RegMsg

        #when added * in *self.email_input , it gives as tuple or else it would give it as a single parameter
        self.driver.find_element(*self.email_input).send_keys(email)
        self.driver.find_element(*self.username_input).send_keys(username)
        self.driver.find_element(*self.password_input).send_keys(password)
        self.driver.find_element(*self.register_button).click()
        creatAcc=CreateAccountPage(self.driver)
        return creatAcc

