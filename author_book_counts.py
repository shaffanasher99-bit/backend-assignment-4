"""Question 2(b): list every author with the number of books they wrote."""
import os

import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "bookstore_project.settings")
django.setup()

from django.db.models import Count  # noqa: E402

from books.models import Author  # noqa: E402


def show_author_book_counts():
    authors = Author.objects.annotate(book_count=Count("books")).order_by("name")
    if not authors:
        print("No authors found in the database.")
        return

    print(f"{'Author':<28} {'Books':>5}")
    print("-" * 34)
    for author in authors:
        print(f"{author.name:<28} {author.book_count:>5}")


if __name__ == "__main__":
    show_author_book_counts()
