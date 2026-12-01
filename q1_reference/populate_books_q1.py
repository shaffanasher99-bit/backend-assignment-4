"""Question 1: populate the Book table (author is a plain CharField)."""
import os
from datetime import date

import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "bookstore_project.settings")
django.setup()

from books.models import Book  # noqa: E402

SAMPLE_BOOKS = [
    ("1984", "George Orwell", date(1949, 6, 8), "9780451524935"),
    ("Animal Farm", "George Orwell", date(1945, 8, 17), "9780451526342"),
    ("Pride and Prejudice", "Jane Austen", date(1813, 1, 28), "9780141439518"),
    ("Emma", "Jane Austen", date(1815, 12, 23), "9780141439587"),
    ("Things Fall Apart", "Chinua Achebe", date(1958, 6, 17), "9780385474542"),
    ("One Hundred Years of Solitude", "Gabriel Garcia Marquez", date(1967, 5, 30), "9780060883287"),
]

for title, author, published, isbn in SAMPLE_BOOKS:
    book, created = Book.objects.get_or_create(
        isbn=isbn,
        defaults={"title": title, "author": author, "published_date": published},
    )
    print(("Created: " if created else "Already exists: ") + book.title)
