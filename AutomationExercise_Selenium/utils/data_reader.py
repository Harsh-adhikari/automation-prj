import os
from openpyxl import load_workbook
from config.config import TEST_DATA_DIR

def read_sheet(sheet, file="test_data.xlsx"):
    """Return rows of an Excel sheet as a list of dicts (first row = headers)."""
    wb = load_workbook(os.path.join(TEST_DATA_DIR, file), data_only=True)
    rows = list(wb[sheet].iter_rows(values_only=True))
    headers = [str(h) for h in rows[0]]
    return [dict(zip(headers, ("" if v is None else v for v in r))) for r in rows[1:] if any(r)]


# - `import os` – Used to handle file paths.
# - `from openpyxl import load_workbook` – Imports the function to read Excel files.
# - `from config.config import TEST_DATA_DIR` – Gets the folder path where test data is stored.
# - `def read_sheet(sheet, file="test_data.xlsx"):` – Defines a function to read a specific Excel sheet.
# - `wb = load_workbook(os.path.join(TEST_DATA_DIR, file), data_only=True)` – Opens the Excel file and reads calculated cell values.
# - `rows = list(wb[sheet].iter_rows(values_only=True))` – Reads all sheet rows as tuples of values.
# - `headers = [str(h) for h in rows[0]]` – Takes the first row as column headers.
# - `return [dict(zip(headers, ("" if v is None else v for v in r))) for r in rows[1:] if any(r)]` – Skips the header and empty rows, replaces empty cells (`None`) with `""`, and converts each remaining row into a dictionary using headers as keys.