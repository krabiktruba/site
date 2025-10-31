from django.urls import path

from blog import admin
from . import views
urlpatterns = [
    path('about/', views.about, name='about'),
    path('', views.home, name='home'),
    path('deepabout/', views.AboutView.as_view(), name='about'),
    path('contact/', views.ContactView.as_view(), name='contact'),
    path('hello/', views.HelloView.as_view(), name='hello'),
    path("users/", views.users_view, name="users"),
    path('articles/', views.articles_view, name="articles"),
    path('main/', views.main, name="main"),
    path('news/', views.news_view, name="news"),
    path('form/', views.form_view, name="form"),
    path('user/<int:id>/', views.user_detail_id, name='user_detail'),
    path('user/<str:username>/', views.user_detail_us, name='user_detail_us'),
    path('blog/', views.blog, name='blog'),
]