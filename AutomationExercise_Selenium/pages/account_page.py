from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class AccountPage(BasePage):
    """Step 2 of signup (account information) + ACCOUNT CREATED page."""
    TITLE_MR = (By.ID, "id_gender1")
    PASSWORD = (By.ID, "password")
    DAY, MONTH, YEAR = (By.ID, "days"), (By.ID, "months"), (By.ID, "years")
    NEWSLETTER, OFFERS = (By.ID, "newsletter"), (By.ID, "optin")
    FIRST, LAST, COMPANY = (By.ID, "first_name"), (By.ID, "last_name"), (By.ID, "company")
    ADDR1, ADDR2 = (By.ID, "address1"), (By.ID, "address2")
    COUNTRY, STATE, CITY = (By.ID, "country"), (By.ID, "state"), (By.ID, "city")
    ZIP, MOBILE = (By.ID, "zipcode"), (By.ID, "mobile_number")
    CREATE_BTN = (By.CSS_SELECTOR, "[data-qa='create-account']")
    CREATED_MSG = (By.CSS_SELECTOR, "[data-qa='account-created']")
    CONTINUE_BTN = (By.CSS_SELECTOR, "[data-qa='continue-button']")

    def fill_account_form(self, u):
        self.click(self.TITLE_MR)
        self.type(self.PASSWORD, u["password"])
        self.select_by_text(self.DAY, "10")
        self.select_by_text(self.MONTH, "May")
        self.select_by_text(self.YEAR, "1998")
        self.click(self.NEWSLETTER)
        self.click(self.OFFERS)
        self.type(self.FIRST, u["first_name"])
        self.type(self.LAST, u["last_name"])
        self.type(self.COMPANY, "QA Co")
        self.type(self.ADDR1, u["address"])
        self.type(self.ADDR2, "Near Test Park")
        self.select_by_text(self.COUNTRY, "India")
        self.type(self.STATE, u["state"])
        self.type(self.CITY, u["city"])
        self.type(self.ZIP, u["zip"])
        self.type(self.MOBILE, u["mobile"])
        self.click(self.CREATE_BTN)

    def created_message(self): return self.text(self.CREATED_MSG)
    def click_continue(self): self.click(self.CONTINUE_BTN)
