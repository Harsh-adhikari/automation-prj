"""BaseTest: browser setup, screenshot on failure, account clean-up, register helper."""
import time, unittest
from utils.driver_factory import create_driver
from utils.screenshots import take_screenshot
from utils.logger import get_logger
from pages.home_page import HomePage
from pages.login_signup_page import LoginSignupPage
from pages.account_page import AccountPage
from pages.products_page import ProductsPage
from pages.product_details_page import ProductDetailsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.contact_page import ContactPage


class BaseTest(unittest.TestCase):
    screenshot_path = None      # read by the HTML report

    def setUp(self):
        self.user = None        # set by register_user(); used for clean-up
        self.log = get_logger()
        self.log.info("START %s", self.id())
        self.driver = create_driver()
        d = self.driver
        self.home, self.login_page, self.account = HomePage(d), LoginSignupPage(d), AccountPage(d)
        self.products, self.details, self.cart = ProductsPage(d), ProductDetailsPage(d), CartPage(d)
        self.checkout, self.contact = CheckoutPage(d), ContactPage(d)

    def run(self, result=None):
        """Wrap run() so we can screenshot BEFORE the browser closes.
        Works on Python 3.10-3.13 (no private unittest internals used)."""
        before = (len(result.failures) + len(result.errors)) if result is not None else 0
        try:
            return super().run(result)
        finally:
            driver = getattr(self, "driver", None)
            if driver:
                if result is not None and (len(result.failures) + len(result.errors)) > before:
                    self.screenshot_path = take_screenshot(driver, self.id())
                    self.log.error("FAILED %s | screenshot: %s", self.id(), self.screenshot_path)
                else:
                    self.log.info("END %s", self.id())
                self._delete_created_account()
                try:
                    driver.quit()
                except Exception:
                    pass

    # ---------- helpers ----------
    def _delete_created_account(self):
        if not self.user:
            return
        try:
            self.login_page.open_login()
            self.login_page.login(self.user["email"], self.user["password"])
            self.home.open("/delete_account")
            self.log.info("Cleaned up account %s", self.user["email"])
        except Exception as exc:
            self.log.warning("Clean-up failed for %s: %s", self.user["email"], exc)

    def new_user_data(self):
        stamp = str(int(time.time() * 1000))
        return {"name": f"QAUser{stamp[-6:]}", "email": f"qa_{stamp}@example.com",
                "password": "Test@1234", "first_name": "Qa", "last_name": "Tester",
                "address": "12 Test Street", "state": "Rajasthan", "city": "Jaipur",
                "zip": "302001", "mobile": "9876543210"}

    def register_user(self):
        """Full signup flow; leaves the browser logged in. Returns the user dict."""
        u = self.new_user_data()
        self.login_page.open_login()
        self.login_page.start_signup(u["name"], u["email"])
        self.account.fill_account_form(u)
        self.user = u                                   # register for clean-up
        self.account_created_msg = self.account.created_message()
        self.account.click_continue()
        return u
