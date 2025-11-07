from django import forms
from .models import Book
from .models import Student

class BookForm(forms.ModelForm):
   class Meta:
       model = Book
       fields = ['title', 'author', 'year', 'price', 'available']
       labels = {
           'title': 'Название',
           'author': 'Автор',
           'year': 'Год',
           'price': 'Цена',
           'available': 'Доступность'
       }
       widgets = {
           'title': forms.TextInput(attrs={'class': 'form-control'}),
           'price': forms.NumberInput(attrs={'min': 0}),
       }

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'age', 'email', 'group']

    def clean_name(self):
        name = self.cleaned_data.get('name')
        if any(ch.isdigit() for ch in name):
            raise forms.ValidationError("Имя не должно содержать цифры")
        if len(name) < 2:
            raise forms.ValidationError("Имя должно содержать минимум 2 символа")
        return name

    def clean_age(self):
        age = self.cleaned_data.get('age')
        if age < 16:
            raise forms.ValidationError("Возраст должен быть не менее 16 лет")
        return age

    def clean(self):
        cleaned = super().clean()
        group = cleaned.get('group')
        age = cleaned.get('age')

        if group and not group.startswith("IT-"):
            self.add_error('group', "Группа должна начинаться с IT-")

        if age and age > 40:
            self.add_error('age', "Слишком взрослый студент для этой группы!")
