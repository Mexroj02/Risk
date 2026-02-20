# tests/test_smoke_pom_structure.py
from pages.home_page import HomePage
from pages.registration_page import RegistrationPage
from utils.test_data import unique_email

def test_pom_navigation_and_signup_page_open(page, base_url):
    home = HomePage(page, base_url)
    reg = RegistrationPage(page, base_url)

    home.open()
    home.go_to_signup_login()

    # signup form ko‘rinyaptimi tekshiramiz
    reg.expect_visible(reg.NAME_INPUT)
    reg.expect_visible(reg.EMAIL_INPUT)

def test_pom_signup_start_only(page, base_url):
    home = HomePage(page, base_url)
    reg = RegistrationPage(page, base_url)

    home.open()
    home.go_to_signup_login()

    reg.start_signup("Test User", unique_email())
    # keyingi sahifa elementlaridan bittasini tekshirish (password input)
    reg.expect_visible(reg.PASSWORD_INPUT)