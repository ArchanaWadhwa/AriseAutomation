from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import time

from Utils.UtilDemo import BrowserUtil


class BasicDetailsPage(BrowserUtil):
    def __init__(self,driver):
        super().__init__(driver)
        self.driver=driver
        self.visiblityOfPage=(By.XPATH, '//*[@id="grid"]/div/div[4]/div/div/div[1]/h2')
        self.firstname_input=(By.ID, 'firstname')
        self.lastname_input=(By.ID, 'lastname')
        self.DOB_input=(By.ID, 'Date')
        self.language_input=(By.CLASS_NAME, 'selected-input')
        self.language_Dropdown=(By.XPATH, "//ul[@class='autocomplete-list']/li")
        self.Next_Button=(By.ID, 'btnBasicSumbit')
        self.ContactDetailsNextButton=(By.ID, "btnLocationSubmit")




    def enterBasicInfo(self,firstname,lastname,dob):
        wait=WebDriverWait(self.driver,20)
        success = wait.until(expected_conditions.visibility_of_element_located(
            self.visiblityOfPage)).text
        assert 'Tell us about yourself' == success
        title=self.title_for_util()
        print(title)
        # fill details in create account page
        self.driver.find_element(*self.firstname_input).send_keys(firstname)
        self.driver.find_element(*self.lastname_input).send_keys(lastname)
        self.driver.find_element(*self.DOB_input).send_keys(dob)
        self.driver.find_element(*self.language_input).send_keys('eng')
        wait.until(expected_conditions.visibility_of_element_located(self.language_Dropdown))
        list = self.driver.find_elements(*self.language_Dropdown)
        print(len(list))
        for i in list:
            if i.text == 'English':
                i.click()
                break
        time.sleep(2)

        # click on Next
        # driver.find_element(By.CLASS_NAME,'formBasic').click()
        self.driver.find_element(*self.Next_Button).click()

        # inside Contact details page
        ContactDetail = wait.until(expected_conditions.visibility_of_element_located(self.ContactDetailsNextButton))