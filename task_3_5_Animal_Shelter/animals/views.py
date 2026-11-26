from django.shortcuts import render
from .models import Animal

# Create your views here.

def home(request):
    return render(request, 'animals/home.html')

def detail(request):
    animals = Animal.objects.order_by('arrival_date')
    return render(request, 'animals/detail.html', {'animals':animals})