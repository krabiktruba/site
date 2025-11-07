from django.http import HttpResponse
from django.views import View
from django.shortcuts import render


def hello(request):
    return HttpResponse('привет')

def about(request):
    return render(request, 'about.html')

def home(request):
    return render(request, "base.html")

class AboutView(View):
    def get(self, request):
        return render(request, 'anomaliya.html')

class ContactView(View):
    def get(self, request):
        return render(request, 'contact.html')

class HelloView(View):
    def get(self, request):
        name = request.GET.get("name", "гость")
        return HttpResponse(f"Ку, Пр {name}!")

def users_view(request):
   users = ["Артем", "Мария", "Денис", "Сауле"]
   context = {
       "title": "Лучшие игроки",
       "users": users,
       "count": len(users)
   }
   return render(request, "users.html", context)

def articles_view(request):
    articles = {
        'articles' : [{"name": "Айжан", "age": 19, "group": "IT-23A"},
   {"name": "Мансур", "age": 20, "group": "IT-23A"},
   {"name": "Алихан", "age": 18, "group": "IT-23B"},
]}
    return render(request, "articlesm.html", articles)

def main(request):
    return render(request, "main.html")

def news_view(request):
    news = {
        'news' : [{"title": "Django 5.0 вышел!", "text": "Вышла новая версия Django."},
        {"title": "Python 3.13", "text": "Добавлены новые возможности!"}],
    }
    return render(request, "news.html", news)

def form_view(request):
   result = None
   if request.method == "POST":
       name = request.POST.get("name")
       message = request.POST.get("message")
       result = f"Спасибо, {name}! Мы получили твоё сообщение: {message}"
   return render(request, "form.html", {"result": result})

def user_detail_id(request, id):
   return render(request, "user.html", {"id": id})
def user_detail_us(request, username):
   return render(request, "user_us.html", {"username": username})

def blog(request):
   return render(request, "blog.html")