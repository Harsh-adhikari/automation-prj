from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from config.config import BROWSER, HEADLESS

def create_driver():
    """Selenium Manager (built into Selenium 4) downloads the right driver automatically."""
    if BROWSER == "edge":
        opts = EdgeOptions()
    else:
        opts = ChromeOptions()
    opts.page_load_strategy = "eager"            # don't wait for slow ad scripts
    opts.add_argument("--window-size=1920,1080")
    opts.add_argument("--disable-notifications")
    if HEADLESS:
        opts.add_argument("--headless=new")
    driver = webdriver.Edge(options=opts) if BROWSER == "edge" else webdriver.Chrome(options=opts)
    if not HEADLESS:
        driver.maximize_window()
    return driver


# Handles file paths
# Imports Selenium WebDriver to control browsers
# Imports Chrome browser settings
# Imports Edge browser settings
# Imports browser and headless settings from config.py

# Creates and configures the browser
# Checks if Edge is selected
# Loads Edge browser settings
# Loads Chrome browser settings

# Waits for HTML to load, not all resources
# Sets browser window size to 1920x1080
# Blocks browser notifications

# Checks if headless mode is enabled
# Runs Chrome without showing its window

# Launches the selected browser with configured settings

# Checks if headless mode is disabled
# Maximizes the visible browser window

# Returns the browser driver for automationnbn                                