import unittest
from tests.base_test import BaseTest

class TestContact(BaseTest):
    def test_CON_001_submit_contact_form_with_valid_data(self):
        self.contact.open_contact()
        self.assertIn("GET IN TOUCH", self.contact.heading_text().upper())
        self.contact.submit_form("QA Tester", "qa.tester@example.com", "Test subject", "Hello, this is a test message.")
        self.assertIn("Success", self.contact.success_text())

if __name__ == "__main__":
    unittest.main()
