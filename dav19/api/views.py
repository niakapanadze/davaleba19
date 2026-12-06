from django.shortcuts import render
from django.db.models import Count, Avg, Max, Min, Sum, Q, F
from .models import Author, Book, Publisher


def orm_tasks(request):
    authors_book_count = Author.objects.annotate(book_count=Count('books'))
    authors_avg_pages = Author.objects.annotate(avg_pages=Avg('books__pages'))
    publishers_max_price = Publisher.objects.annotate(max_price=Max('books__price'))
    publishers_min_price = Publisher.objects.annotate(min_price=Min('books__price'))
    price_stats = Book.objects.aggregate(
        min_price=Min('price'),
        avg_price=Avg('price'),
        max_price=Max('price'),
        total_price=Sum('price'),
    )
    books_increased_price = Book.objects.annotate(new_price=F('price') * 1.2)
    publishers_book_count = Publisher.objects.annotate(book_count=Count('books'))
    authors_max_pages = Author.objects.annotate(max_pages=Max('books__pages'))
    page_stats = Book.objects.aggregate(
        total_pages=Sum('pages'),
        avg_pages=Avg('pages'),
        min_pages=Min('pages'),
        max_pages=Max('pages'),
    )
    authors_long_books = Author.objects.annotate(long_books=Count('books', filter=Q(books__pages__gt=300))).filter(long_books__gt=0)

    context = {
        'authors_book_count': authors_book_count,
        'authors_avg_pages': authors_avg_pages,
        'publishers_max_price': publishers_max_price,
        'publishers_min_price': publishers_min_price,
        'price_stats': price_stats,
        'books_increased_price': books_increased_price,
        'publishers_book_count': publishers_book_count,
        'authors_max_pages': authors_max_pages,
        'page_stats': page_stats,
        'authors_long_books': authors_long_books,
    }
    return render(request, 'orm_tasks.html', context)