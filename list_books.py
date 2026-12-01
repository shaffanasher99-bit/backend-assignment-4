"""Question 1(a): display a list of all books in the database."""
import os

import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "bookstore_project.settings")
django.setup()

from books.models import Book  # noqa: E402


def list_all_books():
    books = Book.objects.all().order_by("id")
    if not books:
        print("No books found in the database.")
        return

    print(f"{'ID':<4} {'Title':<32} {'Author':<24} {'Published':<12} ISBN")
    print("-" * 90)
    for book in books:
        print(
            f"{book.id:<4} {book.title:<32} {str(book.author):<24} "
            f"{book.published_date.isoformat():<12} {book.isbn}"
        )
    print(f"\nTotal books: {books.count()}")


if __name__ == "__main__":
    list_all_books()
