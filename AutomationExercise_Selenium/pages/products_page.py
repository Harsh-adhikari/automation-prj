from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class ProductsPage(BasePage):
    SEARCH = (By.ID, "search_product")
    SEARCH_BTN = (By.ID, "submit_search")
    TITLE = (By.CSS_SELECTOR, ".features_items .title")
    CARDS = (By.CSS_SELECTOR, ".features_items .product-image-wrapper")
    NAMES = (By.CSS_SELECTOR, ".features_items .productinfo p")
    ADD_BTNS = (By.CSS_SELECTOR, ".features_items .productinfo a.add-to-cart")
    VIEW_LINKS = (By.CSS_SELECTOR, ".features_items a[href^='/product_details/']")
    MODAL_CONTINUE = (By.CSS_SELECTOR, "#cartModal button.close-modal")
    MODAL_VIEW_CART = (By.CSS_SELECTOR, "#cartModal a[href='/view_cart']")

    def open_products(self): self.open("/products")
    def search(self, term):
        self.type(self.SEARCH, term)
        self.click(self.SEARCH_BTN)
    def title_text(self): return self.text(self.TITLE)
    def product_names(self):
        return [e.text.strip() for e in self.find_all(self.NAMES)]
    def product_count(self): return len(self.find_all(self.CARDS))
    def open_details(self, index=0):
        links = self.find_all(self.VIEW_LINKS)
        self.driver.execute_script("arguments[0].click();", links[index])
    def add_to_cart(self, index=0):
        """Hover-overlay buttons are hidden, so we use a JS click on the real button."""
        self.find(self.ADD_BTNS)
        btn = self.find_all(self.ADD_BTNS)[index]
        self.driver.execute_script("arguments[0].click();", btn)
        self.visible(self.MODAL_CONTINUE)
    def continue_shopping(self): self.click(self.MODAL_CONTINUE)
    def view_cart_from_modal(self): self.click(self.MODAL_VIEW_CART)
