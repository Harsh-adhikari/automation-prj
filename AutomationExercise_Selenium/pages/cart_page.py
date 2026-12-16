from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CartPage(BasePage):
    ROWS = (By.CSS_SELECTOR, "#cart_info_table tbody tr")
    NAMES = (By.CSS_SELECTOR, "#cart_info_table .cart_description h4 a")
    PRICES = (By.CSS_SELECTOR, "#cart_info_table .cart_price p")
    QTYS = (By.CSS_SELECTOR, "#cart_info_table .cart_quantity button")
    TOTALS = (By.CSS_SELECTOR, "#cart_info_table .cart_total_price")
    DELETE = (By.CSS_SELECTOR, ".cart_quantity_delete")
    EMPTY = (By.ID, "empty_cart")
    CHECKOUT = (By.CSS_SELECTOR, "a.check_out")

    def open_cart(self): self.open("/view_cart")
    def _texts(self, loc): return [e.text.strip() for e in self.find_all(loc)]
    def names(self): return self._texts(self.NAMES)
    def prices(self): return [self.price_to_int(t) for t in self._texts(self.PRICES)]
    def quantities(self): return [int(t) for t in self._texts(self.QTYS)]
    def totals(self): return [self.price_to_int(t) for t in self._texts(self.TOTALS)]
    def item_count(self): return len(self.find_all(self.NAMES))
    def remove_first(self): self.click(self.DELETE)
    def empty_message(self): return self.text(self.EMPTY)
    def proceed_to_checkout(self): self.click(self.CHECKOUT)
