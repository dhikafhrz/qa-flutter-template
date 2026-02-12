from appium.webdriver.common.mobileby import MobileBy
from pages.base_page import BasePage

class TransactionPage(BasePage):

    AMOUNT_FIELD = (MobileBy.ACCESSIBILITY_ID, "amountField")
    DESC_FIELD = (MobileBy.ACCESSIBILITY_ID, "descriptionField")
    SAVE_BUTTON = (MobileBy.ACCESSIBILITY_ID, "saveTransactionButton")

    def add_transaction(self, amount, desc):
        self.type(self.AMOUNT_FIELD, amount)
        self.type(self.DESC_FIELD, desc)
        self.click(self.SAVE_BUTTON)