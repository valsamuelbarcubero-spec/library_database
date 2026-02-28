from rest_framework import viewsets
from .models import Author, Book, Member, Borrow
from .serializers import AuthorSerializer, BookSerializer, MemberSerializer, BorrowSerializer

class AuthorViewSet(viewsets.ModelViewSet):
    """
    API endpoint for Author CRUD operations
    """
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer

class BookViewSet(viewsets.ModelViewSet):
    """
    API endpoint for Book CRUD operations
    """
    queryset = Book.objects.all()
    serializer_class = BookSerializer

class MemberViewSet(viewsets.ModelViewSet):
    """
    API endpoint for Member CRUD operations
    """
    queryset = Member.objects.all()
    serializer_class = MemberSerializer

class BorrowViewSet(viewsets.ModelViewSet):
    """
    API endpoint for Borrow CRUD operations
    """
    queryset = Borrow.objects.all()
    serializer_class = BorrowSerializer