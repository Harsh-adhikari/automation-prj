from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class ContactPage(BasePage):
    NAME = (By.CSS_SELECTOR, "[data-qa='name']")
    EMAIL = (By.CSS_SELECTOR, "[data-qa='email']")
    SUBJECT = (By.CSS_SELECTOR, "[data-qa='subject']")
    MESSAGE = (By.CSS_SELECTOR, "[data-qa='message']")
    SUBMIT = (By.CSS_SELECTOR, "[data-qa='submit-button']")
    SUCCESS = (By.CSS_SELECTOR, ".status.alert-success")
    HEADING = (By.CSS_SELECTOR, ".contact-form h2")

    def open_contact(self): self.open("/contact_us")
    def heading_text(self): return self.text(self.HEADING)
    def submit_form(self, name, email, subject, message):
        self.type(self.NAME, name)
        self.type(self.EMAIL, email)
        self.type(self.SUBJECT, subject)
        self.type(self.MESSAGE, message)
        self.click(self.SUBMIT)
        self.accept_alert()                       # site shows a JS confirm dialog
    def success_text(self): return self.text(self.SUCCESS)
