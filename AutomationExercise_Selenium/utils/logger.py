import logging, os
from config.config import REPORTS_DIR

def get_logger(name="automation"):
    logger = logging.getLogger(name)
    if not logger.handlers:                      # avoid duplicate handlers
        os.makedirs(REPORTS_DIR, exist_ok=True)
        logger.setLevel(logging.INFO)
        fh = logging.FileHandler(os.path.join(REPORTS_DIR, "execution.log"), encoding="utf-8")
        fh.setFormatter(logging.Formatter("%(asctime)s | %(levelname)s | %(message)s"))
        logger.addHandler(fh)
    return logger



#     1. logger.py – Comments
# 1. import logging, os – Import logging to record messages and os to manage folders and file paths.

# 2. from config.config import REPORTS_DIR – Import the location where log files will be saved.

# 3. def get_logger(name="automation"): – Create a function that sets up and returns a logger. Default logger name is automation.

# 4. logger = logging.getLogger(name) – Get or create a logger with the given name.

# 5. if not logger.handlers: – Check if the logger already has a handler to avoid adding duplicate handlers.

# 6. os.makedirs(REPORTS_DIR, exist_ok=True) – Create the reports folder if it doesn't already exist.

# 7. logger.setLevel(logging.INFO) – Set the minimum logging level to INFO. INFO and higher levels will be recorded.

# 8. fh = logging.FileHandler(os.path.join(REPORTS_DIR, "execution.log"), encoding="utf-8") – Create a file handler that saves logging messages in execution.log.

# 9. fh.setFormatter(logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")) – Set the log message format to display date, time, logging level and actual message.

# 10. logger.addHandler(fh) – Connect the file handler to the logger so messages can be saved in the log file.

# 11. return logger – Return the configured logger so other files can use it.

