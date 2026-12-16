import unittest
from tests.base_test import BaseTest

class TestCheckout(BaseTest):
    def _go_to_checkout(self):
        u = self.register_user()
        self.products.open_products()
        self.products.add_to_cart(0)
        self.products.view_cart_from_modal()
        self.cart.proceed_to_checkout()
        return u

    def test_CHK_001_address_details_on_checkout(self):
        u = self._go_to_checkout()
        for text in (self.checkout.delivery_address(), self.checkout.invoice_address()):
            self.assertIn(u["city"], text)
            self.assertIn(u["mobile"], text)

    def test_CHK_002_place_order_with_comment_and_payment(self):
        self._go_to_checkout()
        self.checkout.add_comment("Please deliver in the evening")
        self.checkout.place_order()
        self.checkout.pay()
        self.assertIn("ORDER PLACED", self.checkout.order_placed_text().upper())

if __name__ == "__main__":
    unittest.main()
