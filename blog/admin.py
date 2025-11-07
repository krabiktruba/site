from django.contrib import admin
from .models import Article, Student
from .models import User
from .models import Author
from .models import Tag
from .models import Book

admin.site.register(User)
admin.site.register(Author)

# Команда	Назначение
# list_display	Какие поля показывать в таблице админки
# search_fields	Поиск по указанным полям (строка сверху)
# list_filter	Фильтры справа (дата, теги и т.д.)
# filter_horizontal	Горизонтальный выбор ManyToMany-полей
# ordering	Сортировка записей по умолчанию
# list_per_page	Сколько записей показывать на странице
# short_content()	Кастомное поле (например, короткий контент)
# short_description	Название колонки кастомного метода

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
    list_display = ("title", "author", "year", "price", "available")
    list_filter = ["author", "year"]

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'age', 'group')
    list_filter = ('group',)
