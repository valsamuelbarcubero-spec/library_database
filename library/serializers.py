from rest_framework import serializers
from .models import Author, Book, Member, Borrow

class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = '__all__'

class BookSerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(source='author.author_name', read_only=True)
    
    class Meta:
        model = Book
        fields = ['book_id', 'title', 'isbn', 'author', 'author_name']

class MemberSerializer(serializers.ModelSerializer):
    class Meta:
        model = Member
        fields = '__all__'

class BorrowSerializer(serializers.ModelSerializer):
    member_name = serializers.CharField(source='member.name', read_only=True)
    book_title = serializers.CharField(source='book.title', read_only=True)
    
    class Meta:
        model = Borrow
        fields = ['borrow_id', 'borrow_date', 'return_date', 'member', 'member_name', 'book', 'book_title']