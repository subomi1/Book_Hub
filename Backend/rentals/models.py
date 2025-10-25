from django.db import models
from django.contrib.auth.models import User
from books.models import Book
from datetime import timedelta
from django.utils import timezone

# Create your models here.

def default_due_date():
    return timezone.now() + timedelta(days=7)


class Rentals(models.Model):
    STATUS_CHOICES = [
        ('BORROWED', 'Borrowed'),
        ('RETURNED', 'Returned'),
        ('OVERDUE', 'Overdue')
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    borrwed_at = models.DateTimeField(auto_now_add=True)
    due_date = models.DateTimeField(
        default=default_due_date )
    returned_at = models.DateTimeField(null=True, blank=True)
    status = models.CharField(
        max_length=10, choices=STATUS_CHOICES, default='BORROWED')

    def mark_returned(self):
        """Marks the rental as returned and updates book stock."""
        if self.status != "RETURNED":
            self.status = "RETURNED"
            self.returned_at = timezone.now()
            self.book.stock_count += 1
            self.book.save()
            self.save()

    def save(self, *args, **kwargs):
        if self.status == 'BORROWED' and timezone.now() > self.due_date:
            self.status = 'OVERDUE'
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.user.username} borrowed {self.book.title}"
