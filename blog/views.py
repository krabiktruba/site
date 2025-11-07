from blog.models import Article, Book
from django.http import HttpResponse
from django.db.models import Q
from django.shortcuts import render, redirect
from .forms import BookForm


def admin(request):
    return HttpResponse(request, admin)

def articles_list(request):
   articles = Article.objects.filter(published=True, views__gt=100).order_by('-views')
   return render(request, 'articlesb.html', {'articles': articles})

def books_list(request):
    books_price = Book.objects.filter(price__gte=2000).order_by('-title')
    books_year = Book.objects.filter(year__gte=2010).order_by('-title')
    books_author = Book.objects.filter(author__iexact='толстой').order_by('-title')
    return render(request, 'books.html', {'books_price': books_price, 'books_year': books_year, 'books_author': books_author})

def add_book(request):
   if request.method == 'POST':
       form = BookForm(request.POST)
       if form.is_valid():       # проверка на корректность данных
           form.save()           # автоматическое сохранение в базу
           return redirect('books')  # редирект после сохранения
   else:
       form = BookForm()

   return render(request, 'add_book.html', {'form': form})

from django.shortcuts import render
from .forms import StudentForm

def student_form_view(request):
    message = ""
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            message = "✅ «Данные приняты!»"
            form = StudentForm()  # очистить форму
    else:
        form = StudentForm()

    return render(request, 'student_form.html', {'form': form, 'message': message})

# Create your views here.
