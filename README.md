# TrackIT

A personal expense-tracker app built in Python with a SQLite database, based on an ERD covering User, Account (User's Bank Accounts), Category, Expense, and Budget.

## Features
- User sign-up and login with hashed password storage
- Create/edit/delete accounts and categories
- Log expenses with category and date-range filtering
- Command-line interface tying it all together

## Tech
Python, SQLite (via the built-in `sqlite3` module), `hashlib` for password hashing

## Setup
1. Clone the repo
2. Create a virtual environment: `python -m venv venv`
3. Activate it: `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Mac/Linux)
4. Run the app: `python main.py` (swap in your actual entry-point filename)

## Status
In progress: 25/40 planned tasks complete. Currently adding multi-currency support and budget tracking.