import unittest
from tests.base_test import BaseTest

class TestSignup(BaseTest):
    def test_SIGN_001_signup_form_is_displayed(self):
        self.login_page.open_login()
        self.assertIn("New User Signup", self.login_page.signup_heading_text())

    def test_SIGN_002_full_signup_and_delete_account(self):
        u = self.register_user()
        self.assertIn("ACCOUNT CREATED", self.account_created_msg.upper())
        self.assertIn(u["name"], self.home.logged_in_text())
        self.home.click_delete_account()
        self.assertIn("ACCOUNT DELETED", self.home.account_deleted_text().upper())
        self.user = None                                  # already deleted

    def test_SIGN_003_signup_with_empty_name_and_email(self):
        self.login_page.open_login()
        self.login_page.start_signup("", "")
        self.assertIn("/login", self.login_page.url)      # HTML5 'required' blocks submit
        self.assertTrue(self.login_page.is_signup_heading_visible())

    def test_SIGN_004_signup_with_invalid_email_format(self):
        self.login_page.open_login()
        self.login_page.start_signup("Tester", "invalid-email")
        self.assertIn("/login", self.login_page.url)      # browser email validation blocks submit

    def test_SIGN_005_signup_with_existing_email(self):
        u = self.register_user()
        self.home.click_logout()
        self.login_page.start_signup("Another", u["email"])
        self.assertIn("Email Address already exist", self.login_page.signup_error_text())

if __name__ == "__main__":
    unittest.main()
