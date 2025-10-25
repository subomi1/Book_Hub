from django.db import models
from books.models import Book
from django.contrib.auth.models import User
from django.db.models import Avg
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver

# Create your models here.

class Review(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    ratings = models.IntegerField()
    comments = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    
@receiver([post_save, post_delete], sender=Review)
def update_book_avg_rating(sender, instance, **kwargs):
    book = instance.book
    avg_rating = Review.objects.filter(book=book).aggregate(Avg('ratings'))['ratings__avg'] or 0
    book.avg_rating = avg_rating
    book.save()