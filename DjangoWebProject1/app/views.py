from datetime import datetime
from django.shortcuts import render, redirect
from django.http import HttpRequest
from django.contrib.auth.forms import UserCreationForm
from .forms import FeedbackForm, CommentForm
from django.db import models
from .models import Blog, Comment

def home(request):
    assert isinstance(request, HttpRequest)
    return render(
        request,
        'app/index.html',
        {
            'title': 'Главная',
            'year': datetime.now().year,
            'message': 'Профессиональная установка кондиционеров в Пскове'
        }
    )

def contact(request):
    assert isinstance(request, HttpRequest)
    return render(
        request,
        'app/contact.html',
        {
            'title': 'Контакты',
            'message': 'Свяжитесь с нами для профессионального монтажа сплит-систем.',
            'year': datetime.now().year,
        }
    )

def about(request):
    assert isinstance(request, HttpRequest)
    return render(
        request,
        'app/about.html',
        {
            'title': 'О компании',
            'message': 'Профессиональная установка кондиционеров в Пскове с 2018 года. Гарантия качества на все виды работ.',
            'year': datetime.now().year,
        }
    )

def links(request):
    assert isinstance(request, HttpRequest)
    return render(
        request,
        'app/links.html',
        {
            'title': 'Полезные ресурсы по кондиционерам',
            'year': datetime.now().year,
        }
    )

def pool(request):
    assert isinstance(request, HttpRequest)
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            return render(request, 'app/pool.html', {
                'form': None,
                'data': {'data': form.cleaned_data},
                'title': 'Обратная связь',
                'year': datetime.now().year,
            })
    else:
        form = FeedbackForm()
    return render(request, 'app/pool.html', {'form': form, 'title': 'Обратная связь', 'year': datetime.now().year})

def registration(request):
    assert isinstance(request, HttpRequest)
    if request.method == "POST":
        regform = UserCreationForm(request.POST)
        if regform.is_valid():
            reg_f = regform.save(commit=False)
            reg_f.is_staff = False
            reg_f.is_active = True
            reg_f.is_superuser = False
            reg_f.date_joined = datetime.now()
            reg_f.last_login = datetime.now()
            reg_f.save()
            return redirect('home')
    else:
        regform = UserCreationForm()
    return render(
        request,
        'app/registration.html',
        {
            'regform': regform,
            'year': datetime.now().year,
        }
    )

def blog(request):
    assert isinstance(request, HttpRequest)
    posts = Blog.objects.all().order_by('-posted')
    return render(request, 'app/blog.html', {
        'title': 'Блог',
        'posts': posts,
        'year': datetime.now().year,
    })

def blogpost(request, parametr):
    assert isinstance(request, HttpRequest)
    post_1 = Blog.objects.get(id=parametr)
    comments = Comment.objects.filter(post=parametr)
    if request.method == "POST": 
        form = CommentForm(request.POST)
        if form.is_valid():
            comment_f = form.save(commit=False)
            comment_f.author = request.user 
            comment_f.date = datetime.now() 
            comment_f.post = post_1 
            comment_f.save() 
            return redirect('blogpost', parametr=post_1.id) 
    else:
        form = CommentForm() 
    return render(request, 'app/blogpost.html', {
        'post_1': post_1,
        'comments': comments,  
        'form': form,          
        'year': datetime.now().year,
    })

def videopost(request):
    assert isinstance(request, HttpRequest)
    return render(request, 'app/videopost.html', {
        'title': 'Видеогалерея ProfClima',
        'year': datetime.now().year,
    })
