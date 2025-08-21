import os
import pytest
import pytest_html
from pygments.lexers import html
from selenium import webdriver
from datetime import datetime

driver = None
@pytest.fixture()
def dataLoad():
    print('blah')
    return ['arc@g.com','arc','T3sting@1234']

@pytest.fixture(params=['data','data1','data2'])
def cross(request):
    return request.param

def pytest_addoption(parser):
    parser.addoption("--browser_name", action="store", default="Chrome", help="Browser Search")

@pytest.fixture(scope='function')
def browserInstace(request):
    global driver
    browser_name=request.config.getoption('--browser_name')
    if browser_name == 'Chrome':
        chrome_opt = webdriver.ChromeOptions()
        chrome_opt.add_argument("--start-maximized")
        driver = webdriver.Chrome(options=chrome_opt)


    elif browser_name=='Edge':

        edge_opt=webdriver.EdgeOptions()
        edge_opt.add_argument('--start-maximized')
        driver=webdriver.Edge(options=edge_opt)



    driver.implicitly_wait(5)
    yield driver
    driver.close()
# conftest.py


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    """
    Extends the PyTest Plugin to take and embed screenshot in html report, whenever test fails.
    :param item:
    """
    pytest_html = item.config.pluginmanager.getplugin('html')
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, 'extra', [])

    if report.when == 'call' or report.when == "setup":
        xfail = hasattr(report, 'wasxfail')
        if (report.skipped and xfail) or (report.failed and not xfail):
            reports_dir = os.path.join(os.path.dirname(__file__), 'reports', 'screenshot')
            os.makedirs(reports_dir, exist_ok=True)

            # Sanitize filename to remove invalid characters for Windows
            raw_name = report.nodeid.replace("::", "_")
            safe_name = "".join(c if c.isalnum() or c in ('-', '_', '.') else '_' for c in raw_name)
            file_name = os.path.join(reports_dir, safe_name + ".png")
            print("Screenshot will be saved to: " + file_name)

            _capture_screenshot(file_name)
            if file_name:
                html = (
                    '<div><img src="%s" alt="screenshot" style="width:304px;height:228px;" '
                    'onclick="window.open(this.src)" align="right"/></div>' % file_name
                )
                extra.append(pytest_html.extras.html(html))
    report.extra = extra

def _capture_screenshot(file_name):
    driver.get_screenshot_as_file(file_name)