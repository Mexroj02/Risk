# pages/home_page.py
from .base_page import BasePage

class HomePage(BasePage):
    SIGNUP_LOGIN_LINK = "a[href='/login']"
    PRODUCTS_LINK = "a[href='/products']"
    CART_LINK = "a[href='/view_cart']"
    LOGOUT_LINK = "a[href='/logout']"
    LOGGED_IN_AS = "a:has-text('Logged in as')"

    def open(self):
        self.goto("/")

    def go_to_signup_login(self):
        self.click(self.SIGNUP_LOGIN_LINK)

    def go_to_products(self):
        self.click(self.PRODUCTS_LINK)

    def go_to_cart(self):
        self.click(self.CART_LINK)

    def assert_logged_in(self):
        self.expect_visible(self.LOGGED_IN_AS)

    def logout(self):
        self.click(self.LOGOUT_LINK)