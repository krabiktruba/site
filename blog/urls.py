from django.urls import path
from . import views, admin

urlpatterns = [
    path('admin/', views.admin, name='admin'),
    path('fam/', views.articles_list, name='fam'),
]