from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class ProductDetailsPage(BasePage):
    NAME = (By.CSS_SELECTOR, ".product-information h2")
    INFO = (By.CSS_SELECTOR, ".product-information")
    PRICE = (By.CSS_SELECTOR, ".product-information span span")
    QTY = (By.ID, "quantity")
    ADD_BTN = (By.CSS_SELECTOR, ".product-information button.cart")
    MODAL_VIEW_CART = (By.CSS_SELECTOR, "#cartModal a[href='/view_cart']")

    def open_product(self, pid=1): self.open(f"/product_details/{pid}")
    def name(self): return self.text(self.NAME)
    def info_text(self): return self.text(self.INFO)      # contains Category/Availability/Condition/Brand
    def price(self): return self.text(self.PRICE)
    def set_quantity(self, qty): self.type(self.QTY, str(qty))
    def quantity_value(self): return self.find(self.QTY).get_attribute("value")
    def add_to_cart(self): self.click(self.ADD_BTN)
    def view_cart_from_modal(self): self.click(self.MODAL_VIEW_CART)
