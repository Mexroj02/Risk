# pages/checkout_page.py
from .base_page import BasePage

class CheckoutPage(BasePage):
    COMMENT_TEXTAREA = "textarea[name='message']"
    PLACE_ORDER_BUTTON = "a[href='/payment']"

    def add_comment(self, text: str):
        self.type(self.COMMENT_TEXTAREA, text)

    def place_order(self):
        self.click(self.PLACE_ORDER_BUTTON)