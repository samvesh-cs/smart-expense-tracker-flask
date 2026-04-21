import csv
import re
from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
FILE_NAME = DATA_DIR / "expenses.csv"
BUDGET_FILE = DATA_DIR / "budget.txt"
COLUMNS = ["amount", "category", "date", "description"]
EXPENSE_PATTERN = re.compile(
    r"(?P<amount>-?\d+(?:\.\d+)?),"
    r"(?P<category>[^,\n]+),"
    r"(?P<date>\d{4}-\d{2}-\d{2}|\d{1,2}/\d{1,2}/\d{2,4}),"
)


def save_expense(amount, category, date, description):
    """Append one expense row to the CSV file safely."""
    _ensure_data_directory()
    _ensure_trailing_newline()

    with FILE_NAME.open("a", newline="", encoding="utf-8") as file_handle:
        writer = csv.writer(file_handle)
        writer.writerow([amount, category, date, description])


def load_expenses():
    """Return expenses as a list of dictionaries for the web app."""
    data_frame = _load_expenses_dataframe()
    data_frame["amount"] = pd.to_numeric(data_frame["amount"], errors="coerce").fillna(0.0)
    data_frame["date"] = data_frame["date"].fillna("").astype(str)
    data_frame["description"] = data_frame["description"].fillna("").astype(str)
    data_frame["category"] = data_frame["category"].fillna("").astype(str)
    return data_frame.to_dict(orient="records")


def load_expenses_df():
    """Return expenses as a typed DataFrame for calculations."""
    data_frame = _load_expenses_dataframe()
    data_frame["amount"] = pd.to_numeric(data_frame["amount"], errors="coerce").fillna(0.0)
    data_frame["date"] = pd.to_datetime(data_frame["date"], format="mixed", errors="coerce")
    data_frame["category"] = data_frame["category"].fillna("").astype(str)
    data_frame["description"] = data_frame["description"].fillna("").astype(str)
    return data_frame


def delete_expense(index):
    """Delete one expense by its row index."""
    expenses = load_expenses()
    if index < 0 or index >= len(expenses):
        return False

    expenses.pop(index)
    overwrite_expenses(expenses)
    return True


def overwrite_expenses(expenses):
    """Write the full expense list back to the CSV file."""
    with FILE_NAME.open("w", newline="", encoding="utf-8") as file_handle:
        writer = csv.writer(file_handle)
        for expense in expenses:
            writer.writerow(
                [
                    expense.get("amount", ""),
                    expense.get("category", ""),
                    expense.get("date", ""),
                    expense.get("description", ""),
                ]
            )


def clear_expenses():
    """Delete all saved expenses."""
    _ensure_data_directory()
    FILE_NAME.write_text("", encoding="utf-8")


def save_budget(amount):
    """Save the budget value in a text file."""
    _ensure_data_directory()
    BUDGET_FILE.write_text(str(float(amount)), encoding="utf-8")


def load_budget():
    """Load the budget value or return 0 when missing/invalid."""
    try:
        return float(BUDGET_FILE.read_text(encoding="utf-8").strip())
    except FileNotFoundError:
        return 0.0
    except ValueError:
        return 0.0


def _load_expenses_dataframe():
    """Load CSV data and recover simple malformed rows from older saves."""
    _ensure_data_directory()
    if not FILE_NAME.exists() or FILE_NAME.stat().st_size == 0:
        return pd.DataFrame(columns=COLUMNS)

    file_text = FILE_NAME.read_text(encoding="utf-8").strip()
    if not file_text:
        return pd.DataFrame(columns=COLUMNS)

    parsed_rows = _parse_expense_text(file_text)
    return pd.DataFrame(parsed_rows, columns=COLUMNS)


def _parse_expense_text(file_text):
    """Parse expense records even if two rows were accidentally joined together."""
    matches = list(EXPENSE_PATTERN.finditer(file_text))
    if not matches:
        return []

    parsed_rows = []
    for index, match in enumerate(matches):
        description_start = match.end()
        description_end = matches[index + 1].start() if index + 1 < len(matches) else len(file_text)
        description = file_text[description_start:description_end].strip("\r\n")

        parsed_rows.append(
            {
                "amount": match.group("amount"),
                "category": match.group("category").strip(),
                "date": match.group("date").strip(),
                "description": description.strip(),
            }
        )

    return parsed_rows


def _ensure_trailing_newline():
    """Make sure appended rows never join onto the previous record."""
    _ensure_data_directory()
    if not FILE_NAME.exists() or FILE_NAME.stat().st_size == 0:
        return

    with FILE_NAME.open("rb+") as file_handle:
        file_handle.seek(-1, 2)
        last_character = file_handle.read(1)
        if last_character not in {b"\n", b"\r"}:
            file_handle.write(b"\n")


def _ensure_data_directory():
    """Create the data folder when it does not exist."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
