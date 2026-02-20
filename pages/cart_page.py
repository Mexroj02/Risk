# pages/cart_page.py
from .base_page import BasePage

class CartPage(BasePage):
    CART_TABLE_ROWS = "table.cart_info tbody tr"
    PROCEED_TO_CHECKOUT = "a.check_out"

    # Proceed bosilganda modal chiqib "Register / Login" bo'lishi mumkin
    REGISTER_LOGIN_IN_MODAL = "u:has-text('Register / Login'), a[href='/login']"

    def open(self):
        self.goto("/view_cart")

    def get_cart_items_count(self) -> int:
        return self.page.locator(self.CART_TABLE_ROWS).count()

    def proceed_to_checkout(self):
        self.click(self.PROCEED_TO_CHECKOUT)

    def go_to_register_login_if_needed(self):
        """
        Agar checkout paytida login talab qilsa, login/signup sahifasiga o'tadi.
        """
        try:
            loc = self.page.locator(self.REGISTER_LOGIN_IN_MODAL)
            if loc.count() > 0 and loc.first.is_visible():
                loc.first.click()
        except Exception:
            pass