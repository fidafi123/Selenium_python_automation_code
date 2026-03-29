import pytest

@pytest.fixture(scope="session", autouse=True)
def tc_setup(browser):
    if browser == "chrome":
        print("Launch Chrome")
    elif browser == "ff":
        print("Launch firefox")
    else:
        print("provide a valid browser")
    print("Launch browser")
    print("Login")
    print("Browse products")
    yield
    print("logoff")
    print("Close Browser")

# to pass the arg like browser on cmd
def pytest_addoption(parser):
    parser.addoption("--browser")
    #parser.addoption("--platform")
    # parser.addoption("--url")

@pytest.fixture(scope="session", autouse=True)
def browser(request):
    return request.config.getoption("--browser")

# to pass url
# @pytest.fixture(scope="session", autouse=True)
# def url(request):
#     return request.config.getoption("--url")