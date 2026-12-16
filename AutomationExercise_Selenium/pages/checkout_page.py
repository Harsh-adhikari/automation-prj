from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CheckoutPage(BasePage):
    DELIVERY = (By.ID, "address_delivery")
    INVOICE = (By.ID, "address_invoice")
    COMMENT = (By.CSS_SELECTOR, "textarea[name='message']")
    PLACE_ORDER = (By.CSS_SELECTOR, "a[href='/payment']")
    CARD_NAME = (By.CSS_SELECTOR, "[data-qa='name-on-card']")
    CARD_NO = (By.CSS_SELECTOR, "[data-qa='card-number']")
    CVC = (By.CSS_SELECTOR, "[data-qa='cvc']")
    EXP_M = (By.CSS_SELECTOR, "[data-qa='expiry-month']")
    EXP_Y = (By.CSS_SELECTOR, "[data-qa='expiry-year']")
    PAY = (By.CSS_SELECTOR, "[data-qa='pay-button']")
    ORDER_PLACED = (By.CSS_SELECTOR, "[data-qa='order-placed']")

    def delivery_address(self): return self.text(self.DELIVERY)
    def invoice_address(self): return self.text(self.INVOICE)
    def add_comment(self, text): self.type(self.COMMENT, text)
    def place_order(self): self.click(self.PLACE_ORDER)
    def pay(self, name="Test User", number="4111111111111111", cvc="123", month="12", year="2030"):
        self.type(self.CARD_NAME, name)
        self.type(self.CARD_NO, number)
        self.type(self.CVC, cvc)
        self.type(self.EXP_M, month)
        self.type(self.EXP_Y, year)
        self.click(self.PAY)
    def order_placed_text(self): return self.text(self.ORDER_PLACED)
