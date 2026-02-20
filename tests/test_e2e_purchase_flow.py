# tests/test_e2e_purchase_flow.py
import allure

from pages.home_page import HomePage
from pages.registration_page import RegistrationPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.payment_page import PaymentPage

from utils.test_data import unique_email, user_data, card_data

@allure.title("E2E: Register -> Add 2 products -> Verify cart -> Checkout -> Pay -> Order placed")
@allure.severity(allure.severity_level.CRITICAL)
def test_e2e_buy_two_products(page, base_url):
    home = HomePage(page, base_url)
    reg = RegistrationPage(page, base_url)
    products = ProductPage(page, base_url)
    cart = CartPage(page, base_url)
    checkout = CheckoutPage(page, base_url)
    payment = PaymentPage(page, base_url)

    u = user_data()
    email = unique_email()
    card = card_data()

    with allure.step("Open Home"):
        home.open()
        home.soft_close_popups()

    with allure.step("Open Signup/Login"):
        home.go_to_signup_login()

    with allure.step("Register new user"):
        reg.start_signup(u["name"], email)
        reg.fill_account_info(u["password"], day="1", month="1", year="2000")
        reg.fill_address_info(
            first_name=u["first_name"],
            last_name=u["last_name"],
            address=u["address"],
            country=u["country"],
            state=u["state"],
            city=u["city"],
            zipcode=u["zipcode"],
            mobile=u["mobile"]
        )
        reg.create_account()
        reg.assert_account_created()
        reg.continue_after_created()

    with allure.step("Verify logged in"):
        home.assert_logged_in()

    with allure.step("Go to Products and add 2 items to cart"):
        home.go_to_products()
        products.soft_close_popups()

        # 0 va 1 indexdagi add-to-cart (2ta product)
        products.add_product_to_cart_by_index(0, continue_shopping=True)
        products.add_product_to_cart_by_index(1, continue_shopping=False)  # view cart

    with allure.step("Verify 2 products exist in cart"):
        # Agar modal view cart bosilgan bo'lsa cart ochiladi, bo'lmasa:
        # cart.open()
        count = cart.get_cart_items_count()
        assert count >= 2, f"Cart items count expected >=2, but got {count}"

    with allure.step("Proceed to checkout"):
        cart.proceed_to_checkout()
        cart.soft_close_popups()

    with allure.step("Add comment and place order"):
        checkout.add_comment("Automated checkout via Playwright + Pytest (POM).")
        checkout.place_order()

    with allure.step("Fill payment and confirm order"):
        payment.pay(
            name=card["name_on_card"],
            card=card["card_number"],
            cvc=card["cvc"],
            mm=card["expiry_month"],
            yy=card["expiry_year"]
        )
        payment.assert_order_placed()