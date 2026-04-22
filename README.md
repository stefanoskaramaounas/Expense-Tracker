# 💸 Expense Tracker

A web-based expense tracking application built with **Python** and **Flask**. Track your daily expenses, manage your budget, search by category or date, and edit or delete entries — all through a clean browser interface.

---

## 📋 Table of Contents

- [Requirements](#requirements)
- [Installation](#installation)
- [File Structure](#file-structure)
- [Running the App](#running-the-app)
- [Features](#features)
- [How to Use](#how-to-use)
- [Code Architecture](#code-architecture)
- [Data Format](#data-format)

---

## Requirements

- Python 3.8+
- Flask

```bash
pip install flask
```

---

## Installation

```bash
git clone https://github.com/stefanoskaramaounas/Expense-Tracker.git
cd Expense-Tracker
pip install flask
```

---

## File Structure

```
Expense-Tracker/
│
├── app.py                     # Flask app — routes & main logic
├── classes_expense_tracker.py # Core classes and helper functions
├── expenses.json              # Expense data (auto-generated)
├── balance.json               # Current balance (auto-generated)
├── templates/
│   ├── index.html             # Main page
│   └── edit.html              # Edit expense page
└── README.md
```

---

## Running the App

```bash
python app.py
```

Then open your browser and go to: **http://127.0.0.1:5000**

---

## Features

| Feature | Description |
|---------|-------------|
| ➕ Add Expense | Add a new expense with title, amount, and category |
| 🗑️ Delete Expense | Remove an expense and restore the amount to your balance |
| ✏️ Edit Expense | Update the title, amount, or category of an existing expense |
| 🔍 Search by Category | Filter expenses by category (accent & case insensitive) |
| 📅 Search by Date | Filter expenses by day, month, and/or year |
| 💰 Budget Management | Set and track your remaining balance in real time |
| 📊 Total Calculation | Automatically calculates the total amount spent |

---

## How to Use

1. **Set your budget** — Enter your starting balance on the main page.
2. **Add expenses** — Fill in the title, amount, and category, then click Add.
3. **Search** — Use the category search bar or the date fields to filter results.
4. **Edit** — Click the edit button next to any expense to update it.
5. **Delete** — Click the delete button to remove an expense; the amount is refunded to your balance automatically.

---

## Code Architecture

### `classes_expense_tracker.py`
Contains the core logic used by both the Flask app and any standalone scripts.

| Class / Function | Role |
|-----------------|------|
| `Expenses` | Represents a single expense (title, amount, category, date) |
| `get_balance()` | Reads the current balance from `balance.json` |
| `set_budget()` | Writes a new balance to `balance.json` |
| `add_expense()` | Saves a new expense and deducts from balance |
| `delete_expense()` | Removes an expense and refunds the amount to balance |
| `edit_expense()` | Updates an existing expense and adjusts balance accordingly |
| `get_total_amount()` | Returns the sum of all expense amounts |
| `search_category()` | Filters expenses by category (accent-insensitive) |
| `search_date()` | Filters expenses by day, month, and/or year |
| `normalize_text()` | Strips Greek accents and lowercases text for fuzzy matching |

### `app.py`
Flask application that exposes the following routes:

| Route | Method | Description |
|-------|--------|-------------|
| `/` | GET | Home page — displays all expenses and balance |
| `/add` | POST | Adds a new expense |
| `/delete/<idx>` | GET | Deletes expense at index `idx` |
| `/edit_page/<idx>` | GET | Opens the edit form for expense `idx` |
| `/edit_expense/<idx>` | POST | Saves edits for expense `idx` |
| `/update_budget` | POST | Updates the current balance |
| `/search` | POST | Searches expenses by category |
| `/search_day_month_year` | POST | Searches expenses by date |
| `/get_total` | GET | Returns the total amount spent |

---

## Data Format

### `expenses.json`
```json
[
    {
        "Τίτλος": "freddo espresso",
        "Ποσό": 3.8,
        "Κατηγορία": "ροφήματα",
        "Ημερομηνία συναλλαγής": "30/03/2026"
    }
]
```

### `balance.json`
```json
45.5
```

---

## Example

```
Current Balance: €45.50
Total Spent:     €62.70

# Expenses
| Title         | Amount | Category  | Date       |
|---------------|--------|-----------|------------|
| t-shirt       | €30.00 | ρούχα     | 29/03/2026 |
| kinder bueno  | €2.30  | γλυκά     | 30/03/2026 |
| ρετσίνα       | €4.50  | ποτά      | 02/04/2026 |
```
