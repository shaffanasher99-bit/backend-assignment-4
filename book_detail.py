"""Question 1(b): display details of one book by primary key.

Usage:  python book_detail.py <book_id>
"""
import os
import sys

import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "bookstore_project.settings")
django.setup()

from books.models import Book  # noqa: E402


def show_book(book_id):
    try:
        book = Book.objects.get(pk=book_id)
    except Book.DoesNotExist:
        print(f"No book found with ID {book_id}.")
        return

    print("Book Details")
    print("-" * 40)
    print(f"ID             : {book.id}")
    print(f"Title          : {book.title}")
    print(f"Author         : {book.author}")
    print(f"Published Date : {book.published_date}")
    print(f"ISBN           : {book.isbn}")


if __name__ == "__main__":
    book_id = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    show_book(book_id)
