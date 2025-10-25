from django.urls import path
from .views import add_review, list_all_reviews, delete_review


urlpatterns = [
    path('add-review/<int:id>/', add_review, name="add-review"),
    path('list-reviews/<int:book_id>/', list_all_reviews, name="list-reviews"),
    path('delete-review/<int:review_id>/', delete_review, name="delete-review"),
]


