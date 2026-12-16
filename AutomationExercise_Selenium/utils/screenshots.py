import os, re
from datetime import datetime
from config.config import SCREENSHOT_DIR

def take_screenshot(driver, test_id):
    """Save a PNG and return its absolute path (None if it fails)."""
    os.makedirs(SCREENSHOT_DIR, exist_ok=True)
    safe = re.sub(r"[^A-Za-z0-9_.-]", "_", test_id)
    path = os.path.join(SCREENSHOT_DIR, f"{safe}_{datetime.now():%Y%m%d_%H%M%S}.png")
    try:
        driver.save_screenshot(path)
        return path
    except Exception:
        return None



# 2. screenshot.py – Comments
# 1. import os, re – Import os to manage folders and paths, and re to find and replace characters in text.

# 2. from datetime import datetime – Import datetime to get the current date and time for screenshot filenames.

# 3. from config.config import SCREENSHOT_DIR – Import the folder location where screenshots will be saved.

# 4. def take_screenshot(driver, test_id): – Create a function that takes the browser driver and test ID as inputs.

# 5. """Save a PNG and return its absolute path (None if it fails).""" – Describe the function: save a screenshot and return its path, or None if it fails.

# 6. os.makedirs(SCREENSHOT_DIR, exist_ok=True) – Create the screenshots folder if it doesn't already exist.

# 7. safe = re.sub(r"[^A-Za-z0-9_.-]", "_", test_id) – Replace characters that are not letters, numbers, underscores, dots or hyphens with underscores to make a safe filename.

# 8. path = os.path.join(SCREENSHOT_DIR, f"{safe}_{datetime.now():%Y%m%d_%H%M%S}.png") – Create the screenshot path using the test ID and current date and time to avoid overwriting screenshots.

# 9. try: – Start a block to handle possible errors while taking a screenshot.

# 10. driver.save_screenshot(path) – Capture the current browser screen and save it as a PNG file.

# 11. return path – Return the screenshot file location if successfully saved.

# 12. except Exception: – Catch any error that occurs while taking the screenshot.

# 13. return None – Return None if screenshot capturing fails.
