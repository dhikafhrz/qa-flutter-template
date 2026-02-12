from appium import webdriver
from utils.config import *

def get_driver():
    desired_caps = {
        "platformName": PLATFORM_NAME,
        "deviceName": DEVICE_NAME,
        "app": APP_PATH,
        "automationName": AUTOMATION_NAME
    }

    driver = webdriver.Remote(APPIUM_SERVER, desired_caps)
    driver.implicitly_wait(10)
    return driver