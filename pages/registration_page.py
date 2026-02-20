# pages/registration_page.py
from .base_page import BasePage

class RegistrationPage(BasePage):
    NAME_INPUT = "input[data-qa='signup-name']"
    EMAIL_INPUT = "input[data-qa='signup-email']"
    SIGNUP_BUTTON = "button[data-qa='signup-button']"

    TITLE_MR = "#id_gender1"
    PASSWORD_INPUT = "input[data-qa='password']"
    DAYS_SELECT = "select[data-qa='days']"
    MONTHS_SELECT = "select[data-qa='months']"
    YEARS_SELECT = "select[data-qa='years']"

    FIRST_NAME = "input[data-qa='first_name']"
    LAST_NAME = "input[data-qa='last_name']"
    ADDRESS = "input[data-qa='address']"
    COUNTRY = "select[data-qa='country']"
    STATE = "input[data-qa='state']"
    CITY = "input[data-qa='city']"
    ZIPCODE = "input[data-qa='zipcode']"
    MOBILE_NUMBER = "input[data-qa='mobile_number']"

    CREATE_ACCOUNT_BUTTON = "button[data-qa='create-account']"
    ACCOUNT_CREATED_TEXT = "h2[data-qa='account-created']"
    CONTINUE_BUTTON = "a[data-qa='continue-button']"

    def open(self):
        self.goto("/login")

    def start_signup(self, name: str, email: str):
        self.type(self.NAME_INPUT, name)
        self.type(self.EMAIL_INPUT, email)
        self.click(self.SIGNUP_BUTTON)
        # keyingi form chiqishini kutamiz
        self.expect_visible(self.PASSWORD_INPUT)

    def fill_account_info(self, password: str, day: str = "1", month: str = "1", year: str = "2000"):
        self.click(self.TITLE_MR)
        self.type(self.PASSWORD_INPUT, password)
        self.page.select_option(self.DAYS_SELECT, day)
        self.page.select_option(self.MONTHS_SELECT, month)
        self.page.select_option(self.YEARS_SELECT, year)

    def fill_address_info(
        self,
        first_name: str,
        last_name: str,
        address: str,
        country: str,
        state: str,
        city: str,
        zipcode: str,
        mobile: str
    ):
        self.type(self.FIRST_NAME, first_name)
        self.type(self.LAST_NAME, last_name)
        self.type(self.ADDRESS, address)
        self.page.select_option(self.COUNTRY, country)
        self.type(self.STATE, state)
        self.type(self.CITY, city)
        self.type(self.ZIPCODE, zipcode)
        self.type(self.MOBILE_NUMBER, mobile)

    def create_account(self):
        self.click(self.CREATE_ACCOUNT_BUTTON)

    def assert_account_created(self):
        self.expect_visible(self.ACCOUNT_CREATED_TEXT)

    def continue_after_created(self):
        self.click(self.CONTINUE_BUTTON)