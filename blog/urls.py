from django.urls import path
from . import views, admin

urlpatterns = [
    path('admin/', views.admin, name='admin'),
    path('fam/', views.articles_list, name='fam'),
    path('books/', views.books_list, name='books'),
    path('', views.books_list, name='books_list'),
    path('add/', views.add_book, name='add_book'),
    path('login/', views.student_form_view, name='login'),
]
