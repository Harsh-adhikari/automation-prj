import unittest
from tests.base_test import BaseTest

class TestProductDetails(BaseTest):
    def test_DET_001_product_information_is_displayed(self):
        self.details.open_product(1)
        self.assertEqual(self.details.name(), "Blue Top")
        info = self.details.info_text()
        for label in ("Category", "Availability", "Condition", "Brand"):
            self.assertIn(label, info)
        self.assertIn("Rs.", self.details.price())

    def test_DET_002_quantity_field_accepts_value(self):
        self.details.open_product(1)
        self.details.set_quantity(4)
        self.assertEqual(self.details.quantity_value(), "4")

    def test_DET_003_add_to_cart_from_details_page(self):
        self.details.open_product(1)
        self.details.set_quantity(2)
        self.details.add_to_cart()
        self.details.view_cart_from_modal()
        self.assertEqual(self.cart.names(), ["Blue Top"])
        self.assertEqual(self.cart.quantities(), [2])

if __name__ == "__main__":
    unittest.main()
