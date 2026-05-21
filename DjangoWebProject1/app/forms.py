from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django.db import models
from .models import Comment
from django.utils.translation import gettext_lazy as _

class BootstrapAuthenticationForm(AuthenticationForm):
    """Auth form"""
    username = forms.CharField(max_length=254,
                               widget=forms.TextInput({
                                   'class': 'form-control',
                                   'placeholder': 'User name'}))
    password = forms.CharField(label=_("Password"),
                               widget=forms.PasswordInput({
                                   'class': 'form-control',
                                   'placeholder':'Password'}))

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].label = 'Имя пользователя'
        self.fields['password'].label = 'Пароль'


AGE_CHOICES = [(str(i), str(i)) for i in range(16, 101)]
RATING_CHOICES = [('1','1'),('2','2'),('3','3'),('4','4'),('5','5')]
FEATURES_CHOICES = [
    ('design', 'Дизайн'),
    ('usability', 'Удобство'),
    ('speed', 'Скорость'),
    ('support', 'Поддержка'),
]
CONTACT_PREF_CHOICES = [('email','Email'), ('phone','Телефон'), ('no','Не связываться')]

class FeedbackForm(forms.Form):
    """Форма фидбэка"""
    name = forms.CharField(max_length=100, label='Имя', required=True)
    email = forms.EmailField(label='Email', required=True)
    age = forms.ChoiceField(choices=AGE_CHOICES, label='Возраст', required=False)
    rating = forms.ChoiceField(choices=RATING_CHOICES, widget=forms.RadioSelect, label='Оценка')
    features = forms.MultipleChoiceField(
        choices=FEATURES_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        required=False,
        label='Что понравилось'
    )
    contact_pref = forms.ChoiceField(choices=CONTACT_PREF_CHOICES, label='Предпочтение связи')
    comments = forms.CharField(widget=forms.Textarea(attrs={'rows':4}), label='Комментарии', required=False)
    
class CommentForm (forms.ModelForm):

    class Meta:

        model = Comment # используемая модель

        fields = ('text',) # требуется заполнить только поле text

        labels = {'text': "Комментарий"} # метка к полю формы text