import json
import os
from datetime import datetime, timedelta

BOOKS_FILE = "books.json"
ISSUED_FILE = "issued.json"
LOAN_DAYS = 14
FINE_PER_DAY = 5  # Currency units (e.g., ₹5 or $5) per overdue day


# --- File Handling Helpers ---
def load_data(filename):
  if not os.path.exists(filename):
    return {}
  with open(filename, "r") as file:
    return json.load(file)


def save_data(filename, data):
  with open(filename, "w") as file:
    json.dump(data, file, indent=4)


# --- Core Functions ---
def add_book(books):
  book_id = input("Enter Book ID: ").strip()
  if book_id in books:
    print("Book ID already exists.")
    return
  title = input("Enter Book Title: ").strip()
  author = input("Enter Author Name: ").strip()
  try:
    copies = int(input("Enter Number of Copies: "))
  except ValueError:
    print("Invalid number of copies.")
    return

  books[book_id] = {"title": title, "author": author, "copies": copies}
  save_data(BOOKS_FILE, books)
  print(f"Book '{title}' added successfully.")


def search_books(books):
  query = input("Search by Title, Author, or ID: ").strip().lower()
  found = False
  print("\n--- Search Results ---")
  for book_id, info in books.items():
    if (
        query in book_id.lower()
        or query in info["title"].lower()
        or query in info["author"].lower()
    ):
      print(
          f"ID: {book_id} | Title: {info['title']} | Author: {info['author']} |"
          f" Available: {info['copies']}"
      )
      found = True
  if not found:
    print("No matching books found.")


def issue_book(books, issued):
  book_id = input("Enter Book ID to issue: ").strip()
  if book_id not in books:
    print("Book not found.")
    return
  if books[book_id]["copies"] <= 0:
    print("No copies currently available.")
    return

  borrower = input("Enter Borrower Name: ").strip()
  record_id = f"{book_id}_{borrower.lower().replace(' ', '_')}"

  if record_id in issued:
    print("This borrower already has a copy of this book.")
    return

  issue_date = datetime.now()
  due_date = issue_date + timedelta(days=LOAN_DAYS)

  books[book_id]["copies"] -= 1
  issued[record_id] = {
      "book_id": book_id,
      "title": books[book_id]["title"],
      "borrower": borrower,
      "issue_date": issue_date.strftime("%Y-%m-%d"),
      "due_date": due_date.strftime("%Y-%m-%d"),
  }

  save_data(BOOKS_FILE, books)
  save_data(ISSUED_FILE, issued)
  print(
      f"Book issued to {borrower}. Due Date: {due_date.strftime('%Y-%m-%d')}."
  )


def return_book(books, issued):
  book_id = input("Enter Book ID being returned: ").strip()
  borrower = input("Enter Borrower Name: ").strip()
  record_id = f"{book_id}_{borrower.lower().replace(' ', '_')}"

  if record_id not in issued:
    print("No active issue record found for this book and borrower.")
    return

  due_date_str = issued[record_id]["due_date"]
  due_date = datetime.strptime(due_date_str, "%Y-%m-%d")
  return_date = datetime.now()

  # Calculate fine
  overdue_days = (return_date - due_date).days
  fine = max(0, overdue_days * FINE_PER_DAY)

  # Update records
  if book_id in books:
    books[book_id]["copies"] += 1
  del issued[record_id]

  save_data(BOOKS_FILE, books)
  save_data(ISSUED_FILE, issued)

  print(f"Book returned successfully.")
  if fine > 0:
    print(f"Overdue by {overdue_days} day(s). Total Fine: {fine}")
  else:
    print("Returned on time. No fine.")


def view_issued(issued):
  print("\n--- Currently Issued Books ---")
  if not issued:
    print("No books are currently issued.")
    return
  for record in issued.values():
    print(
        f"Book: {record['title']} (ID: {record['book_id']}) | Borrower:"
        f" {record['borrower']} | Due: {record['due_date']}"
    )


# --- Main Menu ---
def main():
  books = load_data(BOOKS_FILE)
  issued = load_data(ISSUED_FILE)

  while True:
    print("\n=== Library Management System ===")
    print("1. Add Book")
    print("2. Search Books")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. View Issued Books")
    print("6. Exit")

    choice = input("Choose an option (1-6): ").strip()

    if choice == "1":
      add_book(books)
    elif choice == "2":
      search_books(books)
    elif choice == "3":
      issue_book(books, issued)
    elif choice == "4":
      return_book(books, issued)
    elif choice == "5":
      view_issued(issued)
    elif choice == "6":
      print("Exiting system.")
      break
    else:
      print("Invalid choice. Please enter 1-6.")


if __name__ == "__main__":
  main()
