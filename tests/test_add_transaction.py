import allure
from pages.home_page import HomePage
from pages.transaction_page import TransactionPage

@allure.feature("Transaction")
@allure.story("Add Transaction")
def test_add_income(driver):

    home = HomePage(driver)
    transaction = TransactionPage(driver)

    before = home.get_total_balance()

    home.open_add_transaction()
    transaction.add_transaction("100000", "Gaji")

    after = home.get_total_balance()

    assert before != after