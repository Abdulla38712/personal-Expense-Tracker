# Personal Expense Tracker

A command-line application built with Python to record and manage
personal income and expenses. The project uses a JSON file to save
transactions so that data remains available when the application is
closed and reopened.

## Features

-   Add income transactions
-   Add expense transactions
-   Assign categories to expenses
-   View saved transactions
-   Calculate the current balance
-   Delete transactions
-   Generate a monthly summary of income, expenses, savings, and expense
    categories
-   Validate user input and handle common errors
-   Store transaction data locally in a JSON file

## Technologies Used

-   **Python** --- application logic
-   **JSON** --- local data storage
-   **Git and GitHub** --- version control and project hosting

## Requirements

-   Python 3 installed
-   Git (optional, only needed if you clone the repository)

No third-party Python packages are required by the current command-line
version.

## Run the Project

### Option 1: Clone the repository

Open a terminal and run:

``` bash
git clone https://github.com/Abdulla38712/personal-Expense-Tracker.git
cd personal-Expense-Tracker
python main.py
```

### Option 2: Download the ZIP

1.  Open this repository on GitHub.
2.  Select **Code** and then **Download ZIP**.
3.  Extract the ZIP file.
4.  Open the extracted project folder in a terminal.
5.  Run:

``` bash
python main.py
```

If the `python` command is not recognized on Windows, try:

``` bash
py main.py
```

## Data Storage

The application stores transactions in `transactions.json` in the
project folder. The file is used to load existing transactions when the
application starts and save changes made during use.

**Privacy note:** The repository is public. Do not commit real financial
records or other private information. Use sample or fictional
transactions in the public `transactions.json` file.

## Project Structure

``` text
personal_Expense_tracker/
├── main.py
├── transactions.json
└── .gitignore
```

## Project Status

This is a beginner-level Python command-line project built as a
practical learning exercise. A web-based version may be developed
separately in the future.

## Author

Abdulla Shaik

GitHub: [Abdulla38712](https://github.com/Abdulla38712)
