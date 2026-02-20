# pages/base_page.py
from playwright.sync_api import Page, expect

class BasePage:
    def __init__(self, page: Page, base_url: str):
        self.page = page
        self.base_url = base_url

    def goto(self, path: str = ""):
        url = self.base_url + path
        self.page.goto(url, wait_until="domcontentloaded")

    def click(self, locator: str):
        self.page.locator(locator).click()

    def type(self, locator: str, text: str):
        self.page.locator(locator).fill(text)

    def expect_visible(self, locator: str):
        expect(self.page.locator(locator)).to_be_visible()

    def expect_text(self, locator: str, text: str):
        expect(self.page.locator(locator)).to_contain_text(text)

    def soft_close_popups(self):
        """
        Saytda ba'zan pop-up chiqadi. Topilsa yopishga urinamiz.
        Xato bo'lsa ham testni to'xtatmaydi.
        """
        candidates = [
            "button.close-modal",                 # add-to-cart modal
            "button[aria-label='Close']",         # generic close
            "div.modal-content button.close",     # generic modal close
            "button:has-text('×')",
            "button:has-text('Close')",
        ]
        for loc in candidates:
            try:
                el = self.page.locator(loc)
                if el.count() > 0 and el.first.is_visible():
                    el.first.click()
            except Exception:
                pass