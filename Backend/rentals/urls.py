from django.urls import path
from .views import borrow_book, return_book, get_borrowed_books, get_all_rentals



urlpatterns = [
    path('borrow-book/', borrow_book, name='borrow-book'),
    path('get-borrowed-books/', get_borrowed_books, name='get-book'),
    path('get-all-rentals/', get_all_rentals, name='get-rentals'),
    path('return-book/<int:rental_id>/', return_book, name='return-book'),
]
