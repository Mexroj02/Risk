# pages/payment_page.py
from .base_page import BasePage

class PaymentPage(BasePage):
    NAME_ON_CARD = "input[data-qa='name-on-card']"
    CARD_NUMBER = "input[data-qa='card-number']"
    CVC = "input[data-qa='cvc']"
    EXPIRY_MONTH = "input[data-qa='expiry-month']"
    EXPIRY_YEAR = "input[data-qa='expiry-year']"
    PAY_AND_CONFIRM = "button[data-qa='pay-button']"

    ORDER_PLACED_TEXT = "h2[data-qa='order-placed']"

    def pay(self, name: str, card: str, cvc: str, mm: str, yy: str):
        self.type(self.NAME_ON_CARD, name)
        self.type(self.CARD_NUMBER, card)
        self.type(self.CVC, cvc)
        self.type(self.EXPIRY_MONTH, mm)
        self.type(self.EXPIRY_YEAR, yy)
        self.click(self.PAY_AND_CONFIRM)

    def assert_order_placed(self):
        self.expect_visible(self.ORDER_PLACED_TEXT)