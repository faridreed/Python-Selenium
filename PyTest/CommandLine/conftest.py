import pytest
from selenium import webdriver
from pytest_metadata.plugin import metadata_key


@pytest.fixture
def setup(browser):
    if browser == "firefox":
        from selenium.webdriver import Firefox
        from selenium.webdriver.firefox.service import Service
        serv_obj = Service("C:\Drivers\geckodriver-v0.36.0-win64\geckodriver.exe")
        driver = Firefox(service=serv_obj)
    elif browser == "chrome":
        from selenium.webdriver import Chrome
        from selenium.webdriver.chrome.service import Service
        serv_obj = Service("C:\Drivers\chromedriver-win64\chromedriver-win64\chromedriver.exe")
        driver = Chrome(service=serv_obj)
    elif browser == "edge":
        from selenium.webdriver import Edge
        from selenium.webdriver.edge.service import Service
        serv_obj = Service("C:\Drivers\edgedriver_win64\msedgedriver.exe")
        driver = Edge(service=serv_obj)
    return driver

def pytest_addoption(parser): # This will get the value from the CLI
    parser.addoption("--browser")

@pytest.fixture
def browser(request):  # This will return browser value to setup method
    return request.config.getoption("--browser")

# Customizing HTML Reports
# Hook for adding environment info to HTML report

@pytest.hookimpl(tryfirst=True)
def pytest_sessionfinish(session, exitstatus):
    session.config.stash[metadata_key]["foo"] = "bar"

@pytest.mark.optionalhook
def pytest_metadata(metadata):
    metadata.pop('Python', None)
    metadata.pop('Platform', None)