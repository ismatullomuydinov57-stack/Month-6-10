from django.shortcuts import render
from .models import Category, New

# Create your views here.

def home(request):
    categories=Category.objects.all()
    news=New.objects.all()
    context={
        'categories':categories,
        'news':news,
        'title':'News world'
    }
    return render(request, 'main/index.html', context)

def new_detail(request, new_id):
    new=New.objects.get(id=new_id)
    categories=Category.objects.all()
    context={
    'new':new,
    'categories':categories
    }
    return render(request, 'main/detail.html', context)

def new_by_category(request, category_id):
    categories=Category.objects.all()
    news=New.objects.filter(category_id=category_id)
    context = {
        'news': news,
        'categories': categories
    }
    return render(request, 'main/about.html', context)
