from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginSignupPage(BasePage):
    SIGNUP_HEADING = (By.CSS_SELECTOR, ".signup-form h2")
    LOGIN_HEADING = (By.CSS_SELECTOR, ".login-form h2")
    SIGNUP_NAME = (By.CSS_SELECTOR, "[data-qa='signup-name']")
    SIGNUP_EMAIL = (By.CSS_SELECTOR, "[data-qa='signup-email']")
    SIGNUP_BTN = (By.CSS_SELECTOR, "[data-qa='signup-button']")
    LOGIN_EMAIL = (By.CSS_SELECTOR, "[data-qa='login-email']")
    LOGIN_PASSWORD = (By.CSS_SELECTOR, "[data-qa='login-password']")
    LOGIN_BTN = (By.CSS_SELECTOR, "[data-qa='login-button']")
    LOGIN_ERROR = (By.CSS_SELECTOR, ".login-form p")
    SIGNUP_ERROR = (By.CSS_SELECTOR, ".signup-form p")

    def open_login(self): self.open("/login")
    def is_signup_heading_visible(self): return self.is_visible(self.SIGNUP_HEADING)
    def signup_heading_text(self): return self.text(self.SIGNUP_HEADING)
    def login_heading_text(self): return self.text(self.LOGIN_HEADING)

    def start_signup(self, name, email):
        self.type(self.SIGNUP_NAME, name)
        self.type(self.SIGNUP_EMAIL, email)
        self.click(self.SIGNUP_BTN)

    def login(self, email, password):
        self.type(self.LOGIN_EMAIL, email)
        self.type(self.LOGIN_PASSWORD, password)
        self.click(self.LOGIN_BTN)

    def login_error_text(self): return self.text(self.LOGIN_ERROR)
    def signup_error_text(self): return self.text(self.SIGNUP_ERROR)
