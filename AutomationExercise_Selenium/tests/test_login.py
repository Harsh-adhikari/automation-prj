import unittest
from tests.base_test import BaseTest
from utils.data_reader import read_sheet

class TestLogin(BaseTest):
    def test_LOG_001_login_with_valid_credentials(self):
        u = self.register_user()
        self.home.click_logout()
        self.login_page.login(u["email"], u["password"])
        self.assertIn(u["name"], self.home.logged_in_text())

    def test_LOG_002_login_with_wrong_password(self):
        u = self.register_user()
        self.home.click_logout()
        self.login_page.login(u["email"], "WrongPass#1")
        self.assertIn("Your email or password is incorrect", self.login_page.login_error_text())

    def test_LOG_003_login_with_unregistered_email_data_driven(self):
        self.login_page.open_login()
        for row in read_sheet("InvalidLogin"):             # data from Excel
            with self.subTest(email=row["email"]):
                self.login_page.open_login()
                self.login_page.login(row["email"], row["password"])
                self.assertIn(row["expected_error"], self.login_page.login_error_text())

    def test_LOG_004_login_with_empty_fields(self):
        self.login_page.open_login()
        self.login_page.login("", "")
        self.assertIn("/login", self.login_page.url)
        self.assertIn("Login to your account", self.login_page.login_heading_text())

    def test_LOG_005_logout(self):
        self.register_user()
        self.home.click_logout()
        self.assertIn("/login", self.login_page.url)
        self.assertIn("Login to your account", self.login_page.login_heading_text())

    def test_LOG_006_logged_in_label_gone_after_logout(self):
        self.register_user()
        self.home.click_logout()
        self.home.open_home()
        self.assertFalse(self.home.is_logged_in())
        self.assertTrue(self.home.is_login_link_visible())

if __name__ == "__main__":
    unittest.main()
