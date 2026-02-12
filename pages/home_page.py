from appium.webdriver.common.mobileby import MobileBy
from pages.base_page import BasePage

class HomePage(BasePage):

    ADD_BUTTON = (MobileBy.ACCESSIBILITY_ID, "addTransactionButton")
    TOTAL_BALANCE = (MobileBy.ACCESSIBILITY_ID, "totalBalanceText")

    def open_add_transaction(self):
        self.click(self.ADD_BUTTON)

    def get_total_balance(self):
        return self.get_text(self.TOTAL_BALANCE)