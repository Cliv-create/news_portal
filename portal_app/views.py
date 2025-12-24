from django.shortcuts import render, get_object_or_404
from .models import Category, News

def home(request):
    categories = Category.objects.all()
    return render(request, 'portal_app/index.html', {'categories': categories})

def category_detail(request, category_id):
    # Get the category object or 404
    category = get_object_or_404(Category, id=category_id)
    # Get all news related to this category
    news_list = category.news.all()
    
    context = {
        'category': category,
        'news_list': news_list
    }
    return render(request, 'portal_app/category.html', context)

def news_detail(request, news_id):
    # Get specific news article
    news_item = get_object_or_404(News, id=news_id)
    return render(request, 'portal_app/detail.html', {'news': news_item})