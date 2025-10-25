from .views import add_book, get_book, get_single_book, update_book, delete_book
from django.urls import path


urlpatterns = [
    path('add-book/', add_book, name='add-book'),
    path('get-book/', get_book, name='get-book'),
    path('get-book/<int:id>/', get_single_book, name='get-single-book'),
    path('update-book/<int:id>/', update_book, name='update-book'),
    path('delete-book/<int:id>/', delete_book, name='delete-book')
]
