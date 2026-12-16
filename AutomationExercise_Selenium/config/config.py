"""Central settings. Override with environment variables (PowerShell: $env:HEADLESS="true")."""
import os  # Used to interact with the operating system

# Website URL
BASE_URL = os.getenv("BASE_URL", "https://automationexercise.com")

# Maximum wait time in seconds
TIMEOUT = int(os.getenv("TIMEOUT", "15"))

# Browser to use (Chrome or Edge)
BROWSER = os.getenv("BROWSER", "chrome").lower()

# Run browser in background if True
HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"

# Existing account credentials (optional)
EXISTING_EMAIL = os.getenv("AE_EMAIL", "")
EXISTING_PASSWORD = os.getenv("AE_PASSWORD", "")

# Get the main project folder path
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Reports folder path
REPORTS_DIR = os.path.join(ROOT, "reports")

# Screenshots folder path
SCREENSHOT_DIR = os.path.join(REPORTS_DIR, "screenshots")

# Test data folder path
TEST_DATA_DIR = os.path.join(ROOT, "test_data")
