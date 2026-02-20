# utils/test_data.py
import time

def unique_email(prefix: str = "azizbek") -> str:
    return f"{prefix}_{int(time.time())}@example.com"

def user_data():
    return {
        "name": "Test User",
        "password": "Test@12345",
        "first_name": "Test",
        "last_name": "User",
        "address": "Tashkent, Uzbekistan",
        "country": "Canada",      # select option value bo'lishi kerak; "Canada" odatda bor
        "state": "Tashkent",
        "city": "Tashkent",
        "zipcode": "100000",
        "mobile": "+998901234567",
    }

def card_data():
    return {
        "name_on_card": "Test User",
        "card_number": "4111111111111111",
        "cvc": "123",
        "expiry_month": "12",
        "expiry_year": "2030",
    }