import unittest
from tests.base_test import BaseTest
from utils.data_reader import read_sheet

class TestProductsSearch(BaseTest):
    def test_PROD_001_products_page_opens(self):
        self.products.open_products()
        self.assertIn("ALL PRODUCTS", self.products.title_text().upper())
        self.assertGreater(self.products.product_count(), 0)

    def test_PROD_002_search_existing_product(self):
        self.products.open_products()
        self.products.search("Blue Top")
        self.assertIn("SEARCHED PRODUCTS", self.products.title_text().upper())
        self.assertIn("Blue Top", self.products.product_names())

    def test_PROD_003_search_nonexistent_product(self):
        self.products.open_products()
        self.products.search("zzzxyz123")
        self.assertEqual(self.products.product_count(), 0)

    def test_PROD_004_search_with_empty_input(self):
        self.products.open_products()
        self.products.search("")
        self.assertIn("/products", self.products.url)      # must not crash or leave the page

    def test_PROD_005_partial_name_search_data_driven(self):
        for row in read_sheet("Search"):                   # term + minimum results from Excel
            with self.subTest(term=row["term"]):
                self.products.open_products()
                self.products.search(row["term"])
                names = self.products.product_names()
                self.assertGreaterEqual(len(names), int(row["min_results"]))
                for n in names:
                    self.assertIn(row["term"].lower(), n.lower())

    def test_PROD_006_open_details_from_search_results(self):
        self.products.open_products()
        self.products.search("Blue Top")
        self.products.open_details(0)
        self.assertIn("/product_details/", self.products.url)
        self.assertEqual(self.details.name(), "Blue Top")

if __name__ == "__main__":
    unittest.main()
