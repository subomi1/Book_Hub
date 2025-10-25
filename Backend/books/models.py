from django.db import models

# Create your models here.


class Book(models.Model):
    GENRE_CHOICES = [
        ('Fiction', 'Fiction'),
        ('Non-fiction', 'Non-fiction'),
        ('Sci-fi', 'Science Fiction'),
        ('Mystery', 'Mystery'),
        ('Romance', 'Romance'),
        ('Biography', 'Biography'),
        ('Other', 'Other'),
    ]

    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255)
    genre = models.CharField(max_length=50, choices=GENRE_CHOICES)
    description = models.TextField()
    # cover_image = models.ImageField(
    #     upload_to="book_covers/", null=True, blank=True)
    stock_count = models.PositiveIntegerField(default=1)
    avg_rating = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
