class BrowserUtil():

    #from class do super().__init__(driver) so that the util is invoked and driver knows where to take value
    def __init__(self,driver):
        self.driver=driver

    def title_for_util(self):
        return self.driver.title