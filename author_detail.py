"""Question 2(a): display an author's details and the books they wrote.

Usage:  python author_detail.py <author_id>
"""
import os
import sys

import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "bookstore_project.settings")
django.setup()

from books.models import Author  # noqa: E402


def show_author(author_id):
    try:
        author = Author.objects.get(pk=author_id)
    except Author.DoesNotExist:
        print(f"No author found with ID {author_id}.")
        return

    print("Author Details")
    print("-" * 40)
    print(f"ID         : {author.id}")
    print(f"Name       : {author.name}")
    print(f"Birth Date : {author.birth_date}")
    print(f"Country    : {author.country}")

    books = author.books.all().order_by("published_date")
    print(f"\nBooks by {author.name} ({books.count()}):")
    if not books:
        print("  (no books on record)")
    for book in books:
        print(f"  - {book.title} ({book.published_date.year}) | ISBN: {book.isbn}")


if __name__ == "__main__":
    author_id = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    show_author(author_id)
