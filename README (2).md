# Library Management System

A menu-driven Python application for managing a small library. It stores book inventory and active loans in JSON files.

## Features

- Add books with a unique ID, title, author and number of copies.
- Search by title, author or book ID (case-insensitive partial matching).
- Issue books to borrowers, checking availability and duplicate active loans.
- Return books, restore available copies and calculate overdue fines.
- View currently issued books and their due dates.
- Save inventory and loan records between sessions.

## Requirements

- Python 3 (standard library only; no external packages required).

## How to run

1. Download or clone the repository.
2. Open a terminal in the project folder.
3. Run the Python script (replace the filename below if you renamed it):

```bash
python "pythonlibrary (1)(1).py"
```

On systems where Python 3 is installed as `python3`, use that command instead.

## Menu

1. Add Book
2. Search Books
3. Issue Book
4. Return Book
5. View Issued Books
6. Exit

## Loan rules

- Loan period: 14 days.
- Fine: 5 currency units per overdue day.
- A borrower cannot have two active loans for the same book ID.

## Data storage

The program creates and updates these files in the current working directory:

- `books.json` — book inventory and available copies.
- `issued.json` — active loans, borrower names, issue dates and due dates.

The files are created when data is first saved. Keep backups if you need to preserve records.

## Team members

- Rudra Sharma
- Rupam Baidya
- Rupayan Chakroborty
