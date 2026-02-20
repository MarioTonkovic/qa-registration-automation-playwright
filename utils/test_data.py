import random
import string

VALID_FIRST_NAME = "Joyo"
VALID_LAST_NAME = "Bigulica"
VALID_PHONE = "+385123456789"
VALID_STREET = "Test Street 1"
VALID_CITY = "Split"
VALID_ZIP = "21000"
VALID_PASSWORD = "Password123!"

def generate_unique_email():
    suffix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return f"test.user{suffix}@example.com"