from django.shortcuts import render, get_object_or_404, redirect
from .models import Animal
from news.models import Post
from .forms import AnimalForm
from django.contrib.auth.decorators import login_required
# Create your views here.

def home(request):
    animals = Animal.objects.filter(adopted_date__isnull=True).order_by('-arrival_date')
    latest_posts = Post.objects.order_by('-date')[:3]
    return render(request, 'animals/home.html', {'animals':animals, 'latest_posts':latest_posts})

def detail(request, animal_id):
    animal = get_object_or_404(Animal, pk=animal_id)
    return render(request, 'animals/detail.html', {'animal':animal})

@login_required
def create_animal(request):
    form = AnimalForm()
    if request.method == 'GET':
        return render(request, 'animals/create_animal.html', {'form':form})
    else:
        try:
            form = AnimalForm(request.POST)
            newanimal = form.save(commit=False)
            newanimal.user = request.user
            newanimal.save()
            return redirect('home')
        except ValueError:
            return render(request, 'animals/create_animals.html', {'form':form, 'erro':'Bad info'})