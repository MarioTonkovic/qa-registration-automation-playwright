from pages.base_page import BasePage
from playwright.sync_api import expect

class RegisterPage(BasePage):

    def go_to_registration_form(self):
        self.page.click("text=Create New Account")

    def fill_first_name(self, first_name):
        self.page.fill("input[placeholder='Enter your first name']", first_name)

    def fill_last_name(self, last_name):
        self.page.fill("input[placeholder='Enter your last name']", last_name)

    def fill_email(self, email):
        self.page.fill("input[placeholder='Enter your email']", email)

    def fill_phone(self, phone):
        self.page.fill("input[placeholder='Enter your phone number']", phone)

    def fill_street(self, street):
        self.page.fill("input[placeholder='Enter your street address']", street)

    def fill_city(self, city):
        self.page.fill("input[placeholder='Enter your city']", city)

    def fill_zip(self, zip_code):
        self.page.fill("input[placeholder='Enter your ZIP code']", zip_code)

    def fill_password(self, password):
        self.page.fill("input[placeholder='Create a password']", password)

    def fill_confirm_password(self, confirm_password):
        self.page.fill("input[placeholder='Confirm your password']", confirm_password)

    def accept_terms(self):
        self.page.locator("text=I agree to the Terms and Conditions").click()

    def submit(self):
        btn = self.page.get_by_role("button", name="Create Account")
        expect(btn).to_be_visible()
        expect(btn).to_be_enabled()
        btn.scroll_into_view_if_needed()
        btn.click(force=True)

    def get_email_error(self):
        return self.page.locator("text=Invalid")

    def fill_all_required_fields(self, first, last, email, phone, street, city, zip_code, password):
        self.fill_first_name(first)
        self.fill_last_name(last)
        self.fill_email(email)
        self.fill_phone(phone)
        self.fill_street(street)
        self.fill_city(city)
        self.fill_zip(zip_code)
        self.fill_password(password)
        self.fill_confirm_password(password)