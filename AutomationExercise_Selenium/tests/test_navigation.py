import unittest
from tests.base_test import BaseTest

class TestNavigation(BaseTest):
    def test_NAV_001_home_page_loads(self):
        self.home.open_home()
        self.assertIn("Automation Exercise", self.driver.title)
        self.assertTrue(self.home.is_slider_visible())

    def test_NAV_002_category_filter_women_dress(self):
        self.home.open_home()
        self.home.choose_category("Women", "/category_products/1")
        self.assertIn("WOMEN - DRESS", self.home.title_text().upper())

    def test_NAV_003_brand_filter_polo(self):
        self.home.open_home()
        self.home.choose_brand("Polo")
        self.assertIn("BRAND - POLO", self.home.title_text().upper())

    def test_NAV_004_header_links_navigate_correctly(self):
        self.home.open_home()
        for action, part in ((self.home.go_products, "/products"), (self.home.go_cart, "/view_cart"),
                             (self.home.go_contact, "/contact_us"), (self.home.go_login, "/login")):
            with self.subTest(link=part):
                self.home.open_home()
                action()
                self.assertIn(part, self.home.url)

    def test_NAV_005_footer_subscription(self):
        self.home.open_home()
        self.home.subscribe("subscriber@example.com")
        self.assertIn("successfully subscribed", self.home.subscription_message().lower())

    def test_NAV_006_scroll_up_button(self):
        self.home.open_home()
        self.home.click_scroll_up()
        self.home.wait.until(lambda d: self.home.scroll_y() < 200)
        self.assertLess(self.home.scroll_y(), 200)

    def test_NAV_007_test_cases_page_loads(self):
        self.home.open_home()
        self.home.go_test_cases()
        self.assertIn("/test_cases", self.home.url)

if __name__ == "__main__":
    unittest.main()
