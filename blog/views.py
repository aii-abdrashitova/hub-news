from django.shortcuts import render, redirect, get_object_or_404
from .models import blog
from .forms import blogForm

def home(request):
    items = blog.objects.all().order_by('-id')
    return render(request, 'home.html', {'news': items})

def create_news(request):   
    if request.method == 'POST':
        form = blogForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = blogForm()
    return render(request, 'create_news.html', {'form': form})

def detail_news(request, id):
    post = get_object_or_404(blog, id=id) 
    return render(request, 'detail_news.html', {'news': post})

def update_news(request, id):
    blog_item = get_object_or_404(blog, id=id)
    if request.method == 'POST':
        form = blogForm(request.POST, instance=blog_item)
        if form.is_valid():
            form.save()
            return redirect('detail_news', id=blog_item.id) 
    else:
        form = blogForm(instance=blog_item)
    return render(request, 'create_news.html', {'form': form, 'news': blog_item})

def delete_news(request, id):
    news_item = get_object_or_404(blog, id=id) 
    if request.method == 'POST':
        news_item.delete() 
        return redirect('home') 
    return render(request, 'delete_news.html', {'news': news_item})