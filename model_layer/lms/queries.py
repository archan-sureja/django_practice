from models import Author,Book,BorrowRecord,Member,Category
from datetime import date
from django.db.models import Count , Avg , Q
#question 1 
Book.objects.filter(
    published_on__gte=date(2010,1,1),categories__name = "Science Fiction"
    ).order_by("title").distinct()

#question 2 
Author.objects.annotate(book_count = Count("books")).filter(book_count__gte=3)

#question 3 
Book.objects.annotate(borrow_count = Count("borrow_records")).order_by("-borrow_count")[:5]


#question 4 
Member.objects.annotate(borrow_count = Count("borrow_records")).filter(borrow_count__gte=1,borrow_records__returned_on=None)

#question 5 
Category.objects.annotate(avg_page_count = Avg("books__pages") , books_count = Count("books")).filter(books_count__gte=2)


#question 6
borrowed_books = BorrowRecord.objects.values(["book__name"])
Book.objects.filter(
    ~Q(name__in=borrowed_books)
)