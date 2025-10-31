from django.shortcuts import render
from blog.models import Article
from django.http import HttpResponse

def admin(request):
    return HttpResponse(request, admin)

def articles_list(request):
   articles = Article.objects.filter(published=True, views__gt=100).order_by('-views')
   return render(request, 'articles.html', {'articles': articles})
# Create your views here.
