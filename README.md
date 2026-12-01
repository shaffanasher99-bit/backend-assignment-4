# Bookstore – Advanced Back-End Development, Assignment 04

## Setup
```
python -m venv venv
venv\Scripts\activate          # Windows  (Mac/Linux: source venv/bin/activate)
pip install -r requirements.txt
python manage.py makemigrations books
python manage.py migrate
```

## Run
```
python populate_data.py          # sample authors + books
python list_books.py             # Q1(a) all books
python book_detail.py 1          # Q1(b) one book by ID
python author_detail.py 1        # Q2(a) author + their books
python author_book_counts.py     # Q2(b) authors with book counts
```

`q1_reference/` holds the original Question 1 model (author as CharField) and its
populate script, before the Question 2 ForeignKey change.
