"""BasePage: reusable helpers. Only waits/actions here, NO assertions."""
from selenium.common.exceptions import (ElementClickInterceptedException, TimeoutException)
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait, Select
from config.config import BASE_URL, TIMEOUT
from utils.logger import get_logger

AD_REMOVER_JS = """
document.querySelectorAll('iframe[id^="aswift"], iframe[src*="doubleclick"], iframe[src*="googlesyndication"], ins.adsbygoogle, div[id^="google_ads"], [id*="google_vignette"]').forEach(e => e.remove());
document.body.style.overflow = 'auto';
"""

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, TIMEOUT)
        self.log = get_logger()

    # ---- navigation ----
    def open(self, path=""):
        self.driver.get(BASE_URL.rstrip("/") + path)
        self.remove_ads()

    def remove_ads(self):
        """Remove ad iframes / Google vignette overlays that block clicks."""
        try:
            self.driver.execute_script(AD_REMOVER_JS)
        except Exception:
            pass

    # ---- element helpers ----
    def find(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_all(self, locator):
        return self.driver.find_elements(*locator)

    def visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def is_visible(self, locator, timeout=5):
        try:
            WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def click(self, locator):
        el = self.wait.until(EC.element_to_be_clickable(locator))
        try:
            self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", el)
            el.click()
        except ElementClickInterceptedException:     # ad/overlay in the way
            self.log.info("Click intercepted on %s, removing ads + JS click", locator)
            self.remove_ads()
            self.js_click(locator)

    def js_click(self, locator):
        self.driver.execute_script("arguments[0].click();", self.find(locator))

    def type(self, locator, text):
        el = self.visible(locator)
        el.clear()
        el.send_keys(text)

    def text(self, locator):
        return self.visible(locator).text.strip()

    def select_by_text(self, locator, text):
        Select(self.find(locator)).select_by_visible_text(text)

    def accept_alert(self):
        self.wait.until(EC.alert_is_present()).accept()

    def scroll_to_bottom(self):
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

    def scroll_y(self):
        return self.driver.execute_script("return window.pageYOffset;")

    def wait_url_contains(self, part):
        return self.wait.until(EC.url_contains(part))

    @property
    def url(self):
        return self.driver.current_url

    @staticmethod
    def price_to_int(text):
        return int("".join(ch for ch in text if ch.isdigit()))
