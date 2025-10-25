from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework.response import Response
from django.utils import timezone
from .models import Review
from .serializers import ReviewSerializer
from books.models import Book

# Create your views here.
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def add_review(request, id):
    book = Book.objects.filter(id=id).first()
    if not book:
        return Response({"error": "Book not found."}, status=status.HTTP_404_NOT_FOUND)
    if Review.objects.filter(user=request.user, book=book).exists():
        return Response({"error": "You have already reviewed this book."}, status=status.HTTP_400_BAD_REQUEST)
    if book.rentals_set.filter(user=request.user, status='RETURNED').exists() == False:
        return Response({"error": "You can only review books you have borrowed and returned"}, status=status.HTTP_400_BAD_REQUEST)
    serializer = ReviewSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(user=request.user, book=book)
        return Response({"message": "Review added successfully", "review": serializer.data}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def list_all_reviews(request, book_id):
    book = Book.objects.filter(id = book_id).first()
    if not book:
        return Response({"error": "Book not found."}, status=status.HTTP_404_NOT_FOUND)
    reviews = Review.objects.filter(book=book)
    serializer = ReviewSerializer(reviews, many=True)
    return Response({"reviews": serializer.data, "book": {"title": book.title, "avg_rating": book.avg_rating}}, status=status.HTTP_200_OK)   


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_review(request, review_id):
    review = Review.objects.filter(id=review_id, user=request.user).first()
    if not review:
        return Response({"error": "Review not found or you do not have permission to delete this review."}, status=status.HTTP_404_NOT_FOUND)
    review.delete()
    return Response({"message": "Review deleted successfully."}, status=status.HTTP_200_OK)