from django.db import models
from datetime import date
# Create your models here.
class Author(models.Model):
    """ Author model class """
    name = models.CharField(max_length=100)
    bio = models.TextField()
    date_of_birth = models.DateField()
    nationality = models.CharField(max_length=20)

    def __str__(self):
        return self.name 

class Category(models.Model):
    """ category model class"""
    name = models.CharField(max_length=20)
    description = models.TextField()

    def __str__(self):
        return self.name 

class MyBookManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(available_copies__gt=0)
    
class Book(models.Model):
    """ Book model class"""
    title = models.CharField(max_length=20)
    isbn = models.CharField(unique=True)
    pub_date = models.DateField()
    pages = models.IntegerField()
    author = models.ForeignKey(Author,on_delete=models.CASCADE,related_name="books")
    categories = models.ManyToManyField(Category,related_name="books")
    available_copies = models.IntegerField()
    objects = models.Manager()
    available = MyBookManager()

    def __str__(self):
        return str(self.title)
    

class Member(models.Model):
    """ Member model class"""
    name = models.CharField(max_length=20)
    email = models.EmailField(unique=True)
    joined_date = models.DateField(default=date.today)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class BorrowRecord(models.Model):
    """BorrowRecord Model class"""
    book = models.ForeignKey(Book,on_delete=models.CASCADE,related_name="borrow_records")
    member = models.ForeignKey(Member,on_delete=models.CASCADE,related_name="borrow_records")
    borrowed_on = models.DateField(default=date.today)
    due_date = models.DateField()
    returned_on = models.DateField(null=True,blank=True)

    def __str__(self):
        return f"{self.book} borrowed by {self.member.name} on {self.borrowed_on} , due date : {self.due_date} "

    @property
    def is_overdue(self):
        if self.returned_on is None and self.due_date<date.today():
            return True 
        return False 
    
    class Meta:
        ordering = ["-borrowed_on"]
    
