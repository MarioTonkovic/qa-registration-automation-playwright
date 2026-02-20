import pytest
from playwright.sync_api import sync_playwright, expect
from pages.register_page import RegisterPage
from utils.test_data import *
import re

INVALID_EMAILS = [
    "userexample.com",
    "user@",
    "@domain.com",
    "user@domain",
    "user@@domain.com",
    "user@domain@domain.com",
    "user@@@domain.com",
]

@pytest.mark.parametrize("invalid_email", INVALID_EMAILS)
def test_reg_003_invalid_email_validation(invalid_email):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page(viewport={"width": 1600, "height": 900})

        register = RegisterPage(page)
        page.goto("https://qa-test-web-app.vercel.app/index.html")

        register.go_to_registration_form()
        register.fill_all_required_fields(
            VALID_FIRST_NAME,
            VALID_LAST_NAME,
            invalid_email,
            VALID_PHONE,
            VALID_STREET,
            VALID_CITY,
            VALID_ZIP,
            VALID_PASSWORD
        )
        register.accept_terms()

        # makes it click no matter what
        btn = page.get_by_role("button", name="Create Account")
        btn.scroll_into_view_if_needed()
        btn.click(force=True)

        expect(page.get_by_text("Invalid email address")).to_be_visible(timeout=3000)

        # for a clear visual on what's happening (not essential to the testing though)
        page.wait_for_timeout(2000)
        browser.close()


from utils.test_data import generate_unique_email

def test_reg_009_successful_registration():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page(viewport={"width": 1600, "height": 900})

        register = RegisterPage(page)
        page.goto("https://qa-test-web-app.vercel.app/index.html")
        register.go_to_registration_form()

        email = generate_unique_email()

        register.fill_all_required_fields(
            VALID_FIRST_NAME,
            VALID_LAST_NAME,
            email,
            VALID_PHONE,
            VALID_STREET,
            VALID_CITY,
            VALID_ZIP,
            VALID_PASSWORD
        )
        register.accept_terms()

        # again makes the app click
        btn = page.get_by_role("button", name="Create Account")
        btn.scroll_into_view_if_needed()
        btn.click(force=True)

        # after successful registration, have to leave the page
        expect(page).not_to_have_url(re.compile(r".*register\.html.*"), timeout=5000)

        # prints the email so that it can be used for email duplication test
        print("Created user email:", email)

        page.wait_for_timeout(1000)
        browser.close()

def test_reg_011_duplicate_email_prevention():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page(viewport={"width": 1600, "height": 900})

        register = RegisterPage(page)

        # first registration
        page.goto("https://qa-test-web-app.vercel.app/index.html")
        register.go_to_registration_form()

        email = generate_unique_email()

        register.fill_all_required_fields(
            VALID_FIRST_NAME,
            VALID_LAST_NAME,
            email,
            VALID_PHONE,
            VALID_STREET,
            VALID_CITY,
            VALID_ZIP,
            VALID_PASSWORD
        )
        register.accept_terms()

        btn = page.get_by_role("button", name="Create Account")
        btn.scroll_into_view_if_needed()
        btn.click(force=True)

        # again have to leave the register page
        expect(page).not_to_have_url(re.compile(r".*register\.html.*"), timeout=5000)

        # Second registration with the same email
        page.goto("https://qa-test-web-app.vercel.app/index.html")
        register.go_to_registration_form()

        register.fill_all_required_fields(
            VALID_FIRST_NAME,
            VALID_LAST_NAME,
            email,  # same email
            VALID_PHONE,
            VALID_STREET,
            VALID_CITY,
            VALID_ZIP,
            VALID_PASSWORD
        )
        register.accept_terms()

        btn = page.get_by_role("button", name="Create Account")
        btn.scroll_into_view_if_needed()
        btn.click(force=True)

        # expect the error
        expect(page.get_by_text("User with this email already exists")).to_be_visible(timeout=5000)

        # stays on page
        expect(page).to_have_url(re.compile(r".*register\.html.*"), timeout=5000)


def test_reg_001_submit_empty_form():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page(viewport={"width": 1900, "height": 1080})

        register = RegisterPage(page)
        page.goto("https://qa-test-web-app.vercel.app/index.html")
        register.go_to_registration_form()

        btn = page.get_by_role("button", name="Create Account")
        btn.scroll_into_view_if_needed()
        btn.click(force=True)

        expect(page).to_have_url(re.compile(r".*register\.html.*"), timeout=3000)

        # HTML5 required validation (tooltip "Please fill out this field")
        first_required = page.locator("input:invalid").first
        assert first_required.count() == 1

        # we are looking for response like: "Please fill out this field."
        msg = first_required.evaluate("el => el.validationMessage")
        assert "Please" in msg 

        page.wait_for_timeout(1000)
        browser.close()



def test_reg_005_password_minimum_length():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page(viewport={"width": 1600, "height": 900})

        register = RegisterPage(page)
        page.goto("https://qa-test-web-app.vercel.app/index.html")
        register.go_to_registration_form()

        short_password = "123"

        register.fill_all_required_fields(
            VALID_FIRST_NAME,
            VALID_LAST_NAME,
            generate_unique_email(),
            VALID_PHONE,
            VALID_STREET,
            VALID_CITY,
            VALID_ZIP,
            short_password
        )
        register.accept_terms()

        btn = page.get_by_role("button", name="Create Account")
        btn.scroll_into_view_if_needed()
        btn.click(force=True)

        expect(page).to_have_url(re.compile(r".*register\.html.*"), timeout=5000)

        page.wait_for_timeout(1000)
        browser.close()


def test_reg_006_password_mismatch_should_block_registration():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page(viewport={"width": 1900, "height": 1080})

        register = RegisterPage(page)
        page.goto("https://qa-test-web-app.vercel.app/index.html")
        register.go_to_registration_form()

        email = generate_unique_email()

        register.fill_first_name(VALID_FIRST_NAME)
        register.fill_last_name(VALID_LAST_NAME)
        register.fill_email(email)
        register.fill_phone(VALID_PHONE)
        register.fill_street(VALID_STREET)
        register.fill_city(VALID_CITY)
        register.fill_zip(VALID_ZIP)
        register.fill_password("Password123!")
        register.fill_confirm_password("Different123!")  # mismatch
        register.accept_terms()

        btn = page.get_by_role("button", name="Create Account")
        btn.scroll_into_view_if_needed()
        btn.click(force=True)

        # Daj aplikaciji trenutak da eventualno napravi redirect
        page.wait_for_timeout(2000)

        # Ako je redirectalo na login (index.html) -> to je bug
        assert "index.html" not in page.url, \
            f"BUG: Redirected to login despite password mismatch. Current URL: {page.url}"