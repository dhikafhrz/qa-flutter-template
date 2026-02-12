import pytest
from utils.driver_factory import get_driver
import os
import datetime

@pytest.fixture
def driver():
    driver = get_driver()
    yield driver
    driver.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        driver = item.funcargs['driver']
        if not os.path.exists("screenshots"):
            os.makedirs("screenshots")

        file_name = datetime.datetime.now().strftime("%Y%m%d_%H%M%S") + ".png"
        driver.save_screenshot(f"screenshots/{file_name}")