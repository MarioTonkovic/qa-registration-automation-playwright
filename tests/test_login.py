import re
from playwright.sync_api import sync_playwright, expect
from pages.register_page import RegisterPage
from utils.test_data import *
from utils.test_data import generate_unique_email

def create_user_for_login(page):
    register = RegisterPage(page)
    page.goto("https://qa-test-web-app.vercel.app/index.html")
    register.go_to_registration_form()

    email = generate_unique_email()

    register.fill_all_required_fields(
        VALID_FIRST_NAME, VALID_LAST_NAME, email,
        VALID_PHONE, VALID_STREET, VALID_CITY, VALID_ZIP, VALID_PASSWORD
    )
    register.accept_terms()

    btn = page.get_by_role("button", name="Create Account")
    btn.scroll_into_view_if_needed()
    btn.click(force=True)

    expect(page).not_to_have_url(re.compile(r".*register\.html.*"), timeout=5000)
    return email

def test_login_successful():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page(viewport={"width": 1900, "height": 1080})

        email = create_user_for_login(page)

        page.fill("input[placeholder='Enter your email']", email)
        page.fill("input[placeholder='Enter your password']", VALID_PASSWORD)

        btn = page.get_by_role("button", name=re.compile(r"login", re.I))
        btn.scroll_into_view_if_needed()
        btn.click(force=True)

        expect(page).not_to_have_url(re.compile(r".*index\.html.*"), timeout=5000)

        page.wait_for_timeout(1000)
        browser.close()

def test_login_failed_wrong_password():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page(viewport={"width": 1900, "height": 1080})

        email = create_user_for_login(page)

        page.fill("input[placeholder='Enter your email']", email)
        page.fill("input[placeholder='Enter your password']", "WrongPassword123!")

        btn = page.get_by_role("button", name=re.compile(r"login", re.I))
        btn.scroll_into_view_if_needed()
        btn.click(force=True)

        expect(page).to_have_url(re.compile(r".*index\.html.*"), timeout=5000)

        page.wait_for_timeout(1000)
        browser.close()