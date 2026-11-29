from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User

from .models import Task


class BootstrapFormMixin:
    """Добавляет Bootstrap-классы ко всем полям формы, чтобы не прописывать их вручную."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            css_class = 'form-select' if isinstance(field.widget, forms.Select) else 'form-control'
            field.widget.attrs.setdefault('class', css_class)

    def full_clean(self):
        # После проверки помечаем поля с ошибками классом is-invalid —
        # Bootstrap подсветит их красным.
        super().full_clean()
        for name in self.errors:
            if name in self.fields:
                widget = self.fields[name].widget
                widget.attrs['class'] = widget.attrs.get('class', '') + ' is-invalid'


class TaskForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'priority', 'due_date']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Что нужно сделать?', 'autofocus': True}),
            'description': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Подробности (необязательно)'}),
            # type="date" — браузер покажет встроенный календарь
            'due_date': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'),
        }

    def clean_title(self):
        title = self.cleaned_data['title'].strip()
        if not title:
            raise forms.ValidationError('Заголовок не может состоять из одних пробелов.')
        return title


class RegisterForm(BootstrapFormMixin, UserCreationForm):
    class Meta:
        model = User
        fields = ['username']


class LoginForm(BootstrapFormMixin, AuthenticationForm):
    pass
