from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class HomePage(BasePage):
    SLIDER = (By.ID, "slider")
    LOGGED_IN = (By.XPATH, "//a[contains(.,'Logged in as')]")
    LOGOUT = (By.CSS_SELECTOR, "a[href='/logout']")
    DELETE = (By.CSS_SELECTOR, "a[href='/delete_account']")
    ACCOUNT_DELETED = (By.CSS_SELECTOR, "[data-qa='account-deleted']")
    LOGIN_LINK = (By.CSS_SELECTOR, "a[href='/login']")
    PRODUCTS_LINK = (By.CSS_SELECTOR, "header a[href='/products']")
    CART_LINK = (By.CSS_SELECTOR, "header a[href='/view_cart']")
    CONTACT_LINK = (By.CSS_SELECTOR, "header a[href='/contact_us']")
    TESTCASES_LINK = (By.CSS_SELECTOR, "header a[href='/test_cases']")
    SUB_EMAIL = (By.ID, "susbscribe_email")          # note: typo is on the real site
    SUB_BUTTON = (By.ID, "subscribe")
    SUB_SUCCESS = (By.ID, "success-subscribe")
    SCROLL_UP = (By.ID, "scrollUp")
    TITLE = (By.CSS_SELECTOR, ".features_items .title")
    CATEGORY_ROOT = "a[href='#{}']"
    BRAND = "a[href='/brand_products/{}']"

    def open_home(self): self.open("/")
    def is_slider_visible(self): return self.is_visible(self.SLIDER)
    def is_logged_in(self): return self.is_visible(self.LOGGED_IN, 4)
    def logged_in_text(self): return self.text(self.LOGGED_IN)
    def click_logout(self): self.click(self.LOGOUT)
    def click_delete_account(self): self.click(self.DELETE)
    def account_deleted_text(self): return self.text(self.ACCOUNT_DELETED)
    def is_login_link_visible(self): return self.is_visible(self.LOGIN_LINK)
    def go_products(self): self.click(self.PRODUCTS_LINK)
    def go_cart(self): self.click(self.CART_LINK)
    def go_contact(self): self.click(self.CONTACT_LINK)
    def go_test_cases(self): self.click(self.TESTCASES_LINK)
    def go_login(self): self.click(self.LOGIN_LINK)

    def subscribe(self, email):
        self.scroll_to_bottom()
        self.type(self.SUB_EMAIL, email)
        self.click(self.SUB_BUTTON)
    def subscription_message(self): return self.text(self.SUB_SUCCESS)
    def click_scroll_up(self):
        self.scroll_to_bottom()
        self.click(self.SCROLL_UP)
    def choose_category(self, main, sub_href):
        self.click((By.CSS_SELECTOR, self.CATEGORY_ROOT.format(main)))
        self.click((By.CSS_SELECTOR, f"#{main} a[href='{sub_href}']"))
    def choose_brand(self, name): self.click((By.CSS_SELECTOR, self.BRAND.format(name)))
    def title_text(self): return self.text(self.TITLE)
