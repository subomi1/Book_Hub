from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework.response import Response
from django.utils import timezone
from .models import Rentals
from .serializers import RentalSerializer
from books.models import Book

# Create your views here.


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def borrow_book(request):
    book_id = request.data.get('book')
    
    if not book_id:
        return Response({"error": "Book ID is required."}, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        book = Book.objects.get(id = book_id)
        if book.stock_count <= 0:
            return Response({"error": "Book is out of stock."}, status=status.HTTP_400_BAD_REQUEST)
        if Rentals.objects.filter(user=request.user, book=book, status='BORROWED').exists():
            return Response({"error": "You have already borrowed this book."}, status=status.HTTP_400_BAD_REQUEST)
        
        rental = Rentals.objects.create(user=request.user, book=book)
        book.stock_count -= 1
        book.save()
        serializer = RentalSerializer(rental)
        return Response({
            "message": f"You have successfully borrowed '{book.title}'.",
            "rental": serializer.data
        }, status=status.HTTP_201_CREATED)
    except Book.DoesNotExist:
        return Response({"error": "Book not found."}, status=status.HTTP_404_NOT_FOUND)
    
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def return_book(request, rental_id):
    borrowed_book = Rentals.objects.filter(id=rental_id, user=request.user, status='BORROWED').first()
    if not borrowed_book:
        return Response({"error": "No borrowed book found with the given ID."}, status=status.HTTP_404_NOT_FOUND)
    borrowed_book.mark_returned()
    return Response({"message": f"You have successfully returned '{borrowed_book.book.title}'."}, status=status.HTTP_200_OK)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_borrowed_books(request):
    rentals = Rentals.objects.filter(user = request.user)
    serializer = RentalSerializer(rentals, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['GET'])
@permission_classes([IsAdminUser])
def get_all_rentals(request):
    rentals = Rentals.objects.all()
    serliazer = RentalSerializer(rentals, many=True)
    return Response(serliazer.data, status=status.HTTP_200_OK) 