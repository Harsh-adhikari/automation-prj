import unittest
from tests.base_test import BaseTest

class TestCart(BaseTest):
    def test_CART_001_add_single_product(self):
        self.products.open_products()
        self.products.add_to_cart(0)
        self.products.view_cart_from_modal()
        self.assertEqual(self.cart.item_count(), 1)

    def test_CART_002_add_multiple_products_names_prices_quantities(self):
        self.products.open_products()
        self.products.add_to_cart(0)
        self.products.continue_shopping()
        self.products.add_to_cart(1)
        self.products.view_cart_from_modal()
        self.assertEqual(self.cart.item_count(), 2)
        self.assertTrue(all(p > 0 for p in self.cart.prices()))
        self.assertEqual(self.cart.quantities(), [1, 1])

    def test_CART_003_total_equals_price_times_quantity(self):
        self.details.open_product(1)
        self.details.set_quantity(3)
        self.details.add_to_cart()
        self.details.view_cart_from_modal()
        self.assertEqual(self.cart.totals()[0], self.cart.prices()[0] * self.cart.quantities()[0])

    def test_CART_004_remove_product_shows_empty_cart_message(self):
        self.products.open_products()
        self.products.add_to_cart(0)
        self.products.view_cart_from_modal()
        self.cart.remove_first()
        self.assertIn("Cart is empty", self.cart.empty_message())

if __name__ == "__main__":
    unittest.main()
