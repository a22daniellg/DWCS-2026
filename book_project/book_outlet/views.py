from django.shortcuts import render, get_object_or_404
from .models import *
from django.db.models import Q, Avg, Max, Min, Count

# Create your views here.
def home(request):
    return render(request, 'book_outlet/home.html')

def queries(request):
    context = {
        # Basic queries
        'all_books': Book.objects.all(),
        'bestsellers': Book.objects.filter(is_bestselling=True),
        'not_bestsellers': Book.objects.filter(is_bestselling=False),
        #not bestsellers exclude(is_bestselling=True)
        'first': Book.objects.filter(pk=1).first(),
        #'first': get_object_or_404(Book, pk=1)
        'rating_gte_4': Book.objects.filter(rating__gte=4),
        'title_potter': Book.objects.filter(title__icontains='potter'),
        'title_the': Book.objects.filter(title__startswith='The'),
        'rating_1_3': Book.objects.filter(rating__range=(1,3)),
        'author_null': Book.objects.filter(author__isnull=True),
        'top_3': Book.objects.order_by('-rating', 'title')[:3],

        # AND OR NOT
        'and_query': Book.objects.filter(rating__gte=4, is_bestselling=True),
        'or_query': Book.objects.filter(Q(rating=5) | Q(title__icontains='potter')),
        'not_query': Book.objects.filter(~Q(rating=5)),
        'and_or_query': Book.objects.filter(Q(title__icontains='potter') & Q(is_bestselling=True) | Q(rating__gt=3)),

        #Queries across relationships
        'books_rowling': Book.objects.filter(author__last_name='Rowling'),
        'books_madrid': Book.objects.filter(author__address__city='Madrid'),
        'books_spain': Book.objects.filter(published_countries__name='Spain'),
        
        #queries backwards
        'authors_bestsellers': Author.objects.filter(books__is_bestselling=True).distinct,
        'countries_rowling': Country.objects.filter(books__author__last_name='Rowling').distinct,
        'review_5': Book.objects.filter(reviews__rating=5).distinct(),

        #Aggregation
        'stats': Book.objects.aggregate(
            avg_rating=Avg('rating'),
            max_rating=Max('rating'),
            min_rating=Min('rating'),
            num_books=Count('id'),
        ),
    }
    return render(request, 'book_outlet/queries.html', context)