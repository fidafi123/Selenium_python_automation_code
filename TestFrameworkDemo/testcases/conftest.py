import os

import pytest
import pytest_html
from selenium.webdriver.common.by import By
from selenium import webdriver
import logging
from utilities.utils import Utils

log = Utils.custom_logger(loglevel=logging.INFO)

@pytest.fixture(autouse=True)
def setup(request, browser):
    if browser == "chrome":
        driver = webdriver.Chrome()
        # print("Launch Chrome")
        log.info("Launch Chrome")
    elif browser == "firefox":
        driver = webdriver.Firefox()
        # print("Launch firefox")
        log.info("Launch Firefox")
    elif browser == "edge":
        driver = webdriver.Edge()
        # print("Launch Edge")
        log.info("Launch Edge")
    else:
        driver = webdriver.Chrome()
        log.info("Default Launch Chrome")
    driver.get("https://yatra.com/")
    # driver.get(url)
    driver.maximize_window()
    request.cls.driver = driver
    #request.cls.wait = wait

    popup_close = driver.find_elements(By.CSS_SELECTOR, "span[class='style_cross__q1ZoV'] img[alt='cross']")
    if popup_close:
        popup_close[0].click()
    yield
    driver.close()

    # to pass the arg browser
def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome")
    # parser.addoption("--platform")
    # parser.addoption("--url")

@pytest.fixture(scope="session", autouse=True)
def browser(request):
    return request.config.getoption("--browser")

# to pass url
# @pytest.fixture(scope="session", autouse=True)
# def url(request):
#     return request.config.getoption("--

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, "extra", [])
    if report.when == "call":
        # Add URL to report
        extra.append(pytest_html.extras.url("https://www.yatra.com"))
        xfail = hasattr(report, "wasxfail")
        if (report.skipped and xfail) or (report.failed and not xfail):
            driver = item.instance.driver
            # report_directory = os.path.dirname(item.config.option.htmlpath)
            screenshot_dir = os.path.join(os.getcwd(), "screenshots")
            os.makedirs(screenshot_dir, exist_ok=True)
            # file_name = report.nodeid.replace("::", "_") + ".png"

            file_name = report.nodeid.replace("::", "_").replace("/", "_") + ".png"
            destination_file = os.path.join(screenshot_dir, file_name)
            driver.save_screenshot(destination_file)
            if file_name:
                # html = '<div><img src="%s" alt="screenshot" style="width:300px;height:200px;" onclick="window.open(this.src)" align="right"/></div>' % file_name
                html = '<div><img src="../screenshots/%s" alt="screenshot" style="width:300px;height:200px;" onclick="window.open(this.src)" align="right"/></div>' % file_name

                extra.append(pytest_html.extras.html(html))
        report.extra = extra


def pytest_html_report_title(report):
    report.title = "TestFrameworkDemo Report"

