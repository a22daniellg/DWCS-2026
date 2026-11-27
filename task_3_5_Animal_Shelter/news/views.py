from django.shortcuts import render, get_object_or_404
from .models import Post


# Create your views here.
def all_posts(request):
    latest_posts = Post.objects.order_by('-date')[:3]
    return render(request, 'news/all_posts.html', {'latest_posts':latest_posts})

def detail(request, post_id):
    post = get_object_or_404(Post, pk=post_id)
    return render(request, 'news/detail.html', {'post':post})