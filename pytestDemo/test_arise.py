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

    #intialise driver to browserInstance, since we need value from the fixture
    driver=browserInstace

    regPage =RegisterPage(driver)
    regPage.register(data_load["email"],data_load["username"],data_load["password"])

    # invoke it from a class
    createAccount=CreateAccountPage(driver)
    createAccount.createAcc('India')

    # invoke Basic details page
    basicDetails = BasicDetailsPage(driver)
    basicDetails.enterBasicInfo(data_load["firstname"], data_load["lastname"], data_load["DOB"])
