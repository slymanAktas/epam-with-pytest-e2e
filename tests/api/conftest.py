import allure

def pytest_runtest_setup(item):
    allure.dynamic.parent_suite("API")