from rest_framework import serializers
from .models import Rentals
from books.serializers import BookSerializer


class RentalSerializer(serializers.ModelSerializer):
    book = BookSerializer(read_only=True)

    class Meta:
        model = Rentals
        fields = ['id', 'user', 'book', 'borrwed_at',
                  'due_date', 'returned_at', 'status']
        read_only_fields = ['user', 'borrwed_at',
                            'due_date', 'returned_at', 'status']
