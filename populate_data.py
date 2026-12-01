"""Populate the database with sample authors and books."""
import os
from datetime import date

import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "bookstore_project.settings")
django.setup()

from books.models import Author, Book  # noqa: E402

SAMPLE_AUTHORS = [
    ("George Orwell", date(1903, 6, 25), "United Kingdom"),
    ("Jane Austen", date(1775, 12, 16), "United Kingdom"),
    ("Chinua Achebe", date(1930, 11, 16), "Nigeria"),
    ("Gabriel Garcia Marquez", date(1927, 3, 6), "Colombia"),
    ("Bapsi Sidhwa", date(1938, 8, 11), "Pakistan"),
]

SAMPLE_BOOKS = [
    # (title, author name, published date, isbn)
    ("1984", "George Orwell", date(1949, 6, 8), "9780451524935"),
    ("Animal Farm", "George Orwell", date(1945, 8, 17), "9780451526342"),
    ("Pride and Prejudice", "Jane Austen", date(1813, 1, 28), "9780141439518"),
    ("Emma", "Jane Austen", date(1815, 12, 23), "9780141439587"),
    ("Things Fall Apart", "Chinua Achebe", date(1958, 6, 17), "9780385474542"),
    ("One Hundred Years of Solitude", "Gabriel Garcia Marquez", date(1967, 5, 30), "9780060883287"),
    ("Ice Candy Man", "Bapsi Sidhwa", date(1988, 1, 1), "9780956786241"),
]


def populate():
    authors = {}
    for name, birth_date, country in SAMPLE_AUTHORS:
        author, created = Author.objects.get_or_create(
            name=name,
            defaults={"birth_date": birth_date, "country": country},
        )
        authors[name] = author
        print(("Created author: " if created else "Author exists: ") + name)

    for title, author_name, published, isbn in SAMPLE_BOOKS:
        book, created = Book.objects.get_or_create(
            isbn=isbn,
            defaults={
                "title": title,
                "author": authors[author_name],
                "published_date": published,
            },
        )
        print(("Created book: " if created else "Book exists: ") + book.title)


if __name__ == "__main__":
    populate()
