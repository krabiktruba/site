from django.contrib import admin
from .models import Article
from .models import User
from .models import Author
from .models import Tag
from .models import Book

admin.site.register(User)
admin.site.register(Author)

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ("title", "created_at")
    search_fields = ("title", "author")
    list_filter = ["created_at", 'tags',]
    filter_horizontal = ('tags',)

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("title", "created_at")
    list_filter = ["created_at", 'tags',]
