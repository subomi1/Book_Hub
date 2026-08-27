from rest_framework.decorators import api_view, permission_classes, parser_classes
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser
from rest_framework.response import Response
from rest_framework import status
from django.core.paginator import Paginator
from django.db.models import Q

from .serializers import BookSerializer
from .models import Book
from core.responses import success_response, error_response


@api_view(['POST'])
@permission_classes([IsAdminUser])
@parser_classes([MultiPartParser, FormParser, JSONParser])
def add_book(request):
    serializer = BookSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()

        return success_response(
            message="Book added successfully.",
            data=serializer.data,
            status_code=status.HTTP_201_CREATED,
        )

    return error_response(
        message="Validation failed.",
        errors=serializer.errors,
        status_code=status.HTTP_400_BAD_REQUEST,
    )


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_book(request):
    books = Book.objects.all().order_by('-created_at')

    search = request.query_params.get("search")
    if search:
        books = books.filter(
            Q(title__icontains=search) |
            Q(author__icontains=search)
        )

    genre = request.query_params.get("genre")
    if genre and genre.lower() != "all":
        books = books.filter(genre__iexact=genre)

    page_number = request.query_params.get("page", 1)
    page_size = request.query_params.get("page_size", 12)

    paginator = Paginator(books, page_size)
    page_obj = paginator.get_page(page_number)

    serializer = BookSerializer(
        page_obj.object_list,
        many=True,
        context={"request": request}
    )

    return success_response(
        message="Books retrieved successfully.",
        data={
            "results": serializer.data,
            "pagination": {
                "count": paginator.count,
                "total_pages": paginator.num_pages,
                "current_page": page_obj.number,
                "has_next": page_obj.has_next(),
                "has_previous": page_obj.has_previous(),
            },
        },
        status_code=status.HTTP_200_OK,
    )


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_single_book(request, id):
    book = Book.objects.filter(id=id).first()

    if not book:
        return error_response(
            message="Book not found.",
            errors={
                "book": [
                    "No book exists with the provided ID."
                ]
            },
            status_code=status.HTTP_404_NOT_FOUND,
        )

    serializer = BookSerializer(book)

    return success_response(
        message="Book retrieved successfully.",
        data=serializer.data,
        status_code=status.HTTP_200_OK,
    )


@api_view(['PUT'])
@permission_classes([IsAdminUser])
@parser_classes([MultiPartParser, FormParser, JSONParser])
def update_book(request, id):
    book = Book.objects.filter(id=id).first()

    if not book:
        return error_response(
            message="Book not found.",
            errors={
                "book": [
                    "No book exists with the provided ID."
                ]
            },
            status_code=status.HTTP_404_NOT_FOUND,
        )

    serializer = BookSerializer(
        book,
        data=request.data,
        partial=True
    )

    if serializer.is_valid():
        serializer.save()

        return success_response(
            message="Book updated successfully.",
            data=serializer.data,
            status_code=status.HTTP_200_OK,
        )

    return error_response(
        message="Validation failed.",
        errors=serializer.errors,
        status_code=status.HTTP_400_BAD_REQUEST,
    )


@api_view(['DELETE'])
@permission_classes([IsAdminUser])
def delete_book(request, id):
    try:
        book = Book.objects.get(id=id)
        book.delete()

        return Response(
            {"Message": "Book deleted successfully"},
            status=status.HTTP_200_OK,
        )

    except Exception as e:
        return Response(
            {"error": str(e)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )