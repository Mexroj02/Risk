# pages/product_page.py
from .base_page import BasePage

class ProductPage(BasePage):
    SEARCH_INPUT = "#search_product"
    SEARCH_BUTTON = "#submit_search"

    # “Add to cart” buttonlar ko‘p bo‘ladi, shuning uchun index bilan olamiz
    ADD_TO_CART_BUTTONS = "a.add-to-cart"
    CONTINUE_SHOPPING_BUTTON = "button.btn.btn-success.close-modal"
    VIEW_CART_LINK_IN_MODAL = "a[href='/view_cart']"

    def open(self):
        self.goto("/products")

    def search(self, keyword: str):
        self.type(self.SEARCH_INPUT, keyword)
        self.click(self.SEARCH_BUTTON)

    def add_product_to_cart_by_index(self, index: int = 0, continue_shopping: bool = True):
        # hover qilmasa button ko‘rinmasligi mumkin
        item = self.page.locator(self.ADD_TO_CART_BUTTONS).nth(index)
        item.scroll_into_view_if_needed()
        item.hover()
        item.click()

        if continue_shopping:
            self.page.locator(self.CONTINUE_SHOPPING_BUTTON).click()
        else:
            self.page.locator(self.VIEW_CART_LINK_IN_MODAL).click()
# pages/product_page.py
from .base_page import BasePage

class ProductPage(BasePage):
    ADD_TO_CART_BUTTONS = "a.add-to-cart"
    CONTINUE_SHOPPING_BUTTON = "button.btn.btn-success.close-modal"
    VIEW_CART_LINK_IN_MODAL = "a[href='/view_cart']"

    def open(self):
        self.goto("/products")

    def add_product_to_cart_by_index(self, index: int, continue_shopping: bool = True):
        btn = self.page.locator(self.ADD_TO_CART_BUTTONS).nth(index)
        btn.scroll_into_view_if_needed()
        btn.hover()
        btn.click()

        if continue_shopping:
            self.page.locator(self.CONTINUE_SHOPPING_BUTTON).click()
        else:
            self.page.locator(self.VIEW_CART_LINK_IN_MODAL).click()