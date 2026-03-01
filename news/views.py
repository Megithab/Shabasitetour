from django.shortcuts import render
from .models import NewsArticle
from django.contrib.auth.decorators import login_required

@login_required
def news_list(request):
    articles = NewsArticle.objects.filter(is_published=True)
    return render(request, 'news/list.html', {'articles': articles})