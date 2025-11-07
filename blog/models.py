from django.db import models

class User(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    age = models.IntegerField(default=18)
    bio = models.TextField(max_length=500)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Category(models.Model):
    name = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Author(models.Model):
   name = models.CharField(max_length=50)
   email = models.EmailField(unique=True)

   def __str__(self):
       return self.name


class Tag(models.Model):
   name = models.CharField(max_length=30, unique=True)

   def __str__(self):
       return self.name


class Article(models.Model):
   title = models.CharField(max_length=100)
   published = models.BooleanField(default=False)
   content = models.TextField()
   author = models.ForeignKey(Author, on_delete=models.CASCADE)
   tags = models.ManyToManyField(Tag)
   created_at = models.DateTimeField(auto_now_add=True)
   views = models.PositiveIntegerField(default=0)

   def __str__(self):
       return self.title

class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    year = models.IntegerField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    available = models.BooleanField(default=True)


class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField()
    group = models.CharField(max_length=50)

    def __str__(self):
        return self.name

# Create your models here.
