
from django.shortcuts import render
import math

MYSELF = {
    'fio': 'дашка лях',
    'email': 'luakhdaria@edu.hse',
    'phone': '+7 (999) 999-99-99',
    'photo': 'https://avatars.mds.yandex.net/i?id=e3c65723bdc4443ae6f7c3f92c5499cb_sr-4860138-images-thumbs&n=13',
}

PROGRAM = {
    'name': 'Социология и социальная информатика',
    'description': 'Программа готовит специалистов по анализу социальных данных.',
    'head': {
        'fio': 'Проф. Маршироф Виктор Викторович ',
        'email': 'marshiriv@university.ru',
        'photo': 'https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?w=200&h=200&fit=crop',
    },
    'manager': {
        'fio': 'Елена Васильева',
        'email': 'e.vasilieva@university.ru',
        'photo': 'https://images.unsplash.com/photo-1580489944761-15a19d654956?w=200&h=200&fit=crop',
    }
}

CLASSMATES = [
    {
        'fio': 'Мане Айрапетян',
        'email': 'a.sokolova@edu.ru',
        'phone': '+7 (111) 222-33-44',
        'photo': 'https://data.chpic.su/stickers/d/dkdurak/dkdurak_012.webp',
    },
    {
        'fio': 'Дмитрий Волков',
        'email': 'd.volkov@edu.ru',
        'phone': '+7 (222) 333-44-55',
        'photo': 'https://images.unsplash.com/photo-1500648767791-00dcc994a43e?w=200&h=200&fit=crop',
    },
    {
        'fio': 'Иванов Иван',
        'email': 'i.volkov@edu.ru',
        'phone': '+7 (222) 333-44-55',
        'photo': 'https://images.unsplash.com/photo-1500648767791-00dcc994a43e?w=200&h=200&fit=crop',
    },
]

def home(request):
    return render(request, 'main/home.html', {'myself': MYSELF})

def program(request):
    return render(request, 'main/program.html', {'program': PROGRAM})

def classmates(request):
    return render(request, 'main/classmates.html', {'classmates': CLASSMATES})

def task(request):
    S = 100
    R = 5
    K = 2
    a = math.sqrt(S)
    required = 2*R + 2*K
    result = "МОЖНО разместить" if a >= required else "НЕЛЬЗЯ разместить"
    
    return render(request, 'main/task.html', {
        'S': S, 'R': R, 'K': K,
        'a': round(a, 2), 'required': round(required, 2), 'result': result
    })