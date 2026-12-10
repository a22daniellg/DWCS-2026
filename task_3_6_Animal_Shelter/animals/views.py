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
            form = AnimalForm(request.POST, request.FILES)
            newanimal = form.save(commit=False)
            newanimal.user = request.user
            newanimal.save()
            return redirect('home')
        except ValueError:
            return render(request, 'animals/create_animal.html', {'form':form, 'erro':'Bad info'})

@login_required
def edit_animal(request, animal_id):
    animal = get_object_or_404(Animal, pk=animal_id, user=request.user)
    if request.method == 'GET':
        form = AnimalForm(instance=animal)
        return render(request, 'animals/animal_form.html', {'form':form, 'animal':animal, 'title':'Edit ' + animal.name})
    else:
        form = AnimalForm(request.POST, request.FILES, instance=animal)
        form.save()
        return redirect('detail', animal.id)

@login_required
def delete_animal(request, animal_id):
    animal = get_object_or_404(Animal, pk=animal_id)
    if request.method == 'POST':
        animal.delete()
        return redirect('home')

@login_required
def adopt_animal(request, animal_id):
    animal = get_object_or_404(Todo, pk=animal_id)
    if request.method == 'POST':
        animal.adopted_date = timezone.now()
        animal.save()
        return redirect('home')