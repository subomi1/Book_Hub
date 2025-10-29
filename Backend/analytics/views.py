from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Count, Avg
from django.contrib.auth.models import User
from books.models import Book
from rentals.models import Rentals
from books.serializers import BookSerializer  # 👈 Add this import


@api_view(['GET'])
@permission_classes([IsAuthenticated, IsAdminUser])
def analytics_overview(request):
    total_books = Book.objects.count()
    total_rentals = Rentals.objects.count()
    total_users = User.objects.count()
    active_rentals = Rentals.objects.filter(status='BORROWED').count()
    overdue_rentals = Rentals.objects.filter(status='OVERDUE').count()

    # Top 5 most borrowed books
    most_borrowed_books = (
        Book.objects.annotate(total_borrowed=Count('rentals'))
        .order_by('-total_borrowed')[:5]
    )

    # Serialize top books
    most_borrowed_books_data = BookSerializer(most_borrowed_books, many=True).data

    # Average of all average ratings
    average_ratings = Book.objects.aggregate(avg_rating=Avg('avg_rating'))

    data = {
        "total_books": total_books,
        "total_rentals": total_rentals,
        "total_users": total_users,
        "active_rentals": active_rentals,
        "overdue_rentals": overdue_rentals,
        "most_borrowed_books": most_borrowed_books_data,
        "average_ratings": average_ratings['avg_rating'],
    }

    return Response(data, status=status.HTTP_200_OK)
    