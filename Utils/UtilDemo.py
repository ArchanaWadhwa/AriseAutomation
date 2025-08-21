from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class BrowserUtil():

    #from class do super().__init__(driver) so that the util is invoked and driver knows where to take value
    def __init__(self,driver):
        self.driver=driver

    def title_for_util(self):
        return self.driver.title

    def waitUtil(self, by_locator, timeout=20):
        return WebDriverWait(self.driver, timeout).until(expected_conditions.visibility_of_element_located(by_locator))