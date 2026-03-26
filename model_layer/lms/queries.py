from models import Author,Book,BorrowRecord,Member,Category
from datetime import date
from django.db.models import Count , Avg , Q

# Q1 — All books published after 2010 that belong to the "Science Fiction" category, ordered by title
# Q2 — Authors who have written more than 3 books, annotated with a book_count field
# Q3 — The top 5 most borrowed books of all time (by total borrow count), with the book title included
# Q4 — All active members who currently have at least one unreturned borrow record (returned_on is null)
# Q5 — For each category, the average number of pages across its books — include only categories that have at least 2 books
# Q6 — Books that have never been borrowed (use a subquery or annotation, not a Python set operation)
#question 1 
Book.objects.filter(
    published_on__gte=date(2010,1,1),categories__name = "Science Fiction"
    ).order_by("title").distinct()

#question 2 
Author.objects.annotate(book_count = Count("books")).filter(book_count__gte=3)

#question 3 
Book.objects.annotate(borrow_count = Count("borrow_records")).order_by("-borrow_count")[:5]


#question 4 
Member.objects.filter(
    borrow_records__returned_on=None
).distinct()

#question 5 
Category.objects.annotate(avg_page_count = Avg("books__pages") , books_count = Count("books")).filter(books_count__gte=2)


#question 6
borrowed_books = BorrowRecord.objects.values_list("book_id", flat=True)

Book.objects.filter(
    ~Q(id__in=borrowed_books)
)